#!/usr/bin/env python3
"""Fetch 10 years of journal-article metadata from Crossref for the SEJE static site.

Use: python scripts/update_articles.py [--journal science-education]
Crossref abstracts are analyzed transiently and are NOT saved, to reduce copyright risk.
"""
from __future__ import annotations
import argparse
import datetime as dt
import html
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SITE_DATA = ROOT / "data"
ROWS = 400
MAX_PAGES = 32
EXCLUDE = re.compile(r"^(?:correction|erratum|corrigendum|retraction|editorial|book review|publisher'?s note|editor'?s note)\b", re.I)
METHOD_PATTERNS = [
    ("review", re.compile(r"\bsystematic (?:literature )?review\b|\bscoping review\b|\bmeta.analysis\b|\bmeta.synthesis\b|\bliterature review\b|\bcritical review\b", re.I)),
    ("mixed", re.compile(r"\bmixed[ -]?methods?\b|\bconvergent (?:mixed)? design\b|\bexplanatory sequential\b|\bexploratory sequential\b", re.I)),
    ("qualitative", re.compile(r"\bqualitative\b|\bethnograph\w*\b|\bphenomenolog\w*\b|\binterview study\b|\bgrounded theory\b|\bthematic analysis\b|\bnarrative inquiry\b", re.I)),
    ("quantitative", re.compile(r"\bquantitative\b|\bstructural equation model\w*\b|\bregression analysis\b|\brandomized control\w*\b|\bquasi[ -]?experiment\w*\b|\bfactor analysis\b", re.I)),
    ("conceptual", re.compile(r"\bconceptual (?:framework|paper|analysis)\b|\btheoretical (?:framework|analysis|paper)\b|\bposition paper\b", re.I)),
]


DESIGN_PATTERNS = [
    ("survey", re.compile(r"\bsurvey (?:study|research|design|data)\b|\bquestionnaire\b|\bcross.sectional\b", re.I)),
    ("experiment", re.compile(r"\brandomized (?:controlled )?trial\b|\bexperimental (?:design|study)\b|\bquasi[ -]?experiment\w*\b|\bcontrol group\b", re.I)),
    ("case-study", re.compile(r"\bcase stud(?:y|ies)\b|\bmultiple.case study\b", re.I)),
    ("design-based", re.compile(r"\bdesign.based research\b|\bdesign.based study\b|\bdesign.based implementation\b", re.I)),
    ("action-research", re.compile(r"\baction research\b|\bparticipatory action\b", re.I)),
    ("ethnography", re.compile(r"\bethnograph\w*\b", re.I)),
    ("longitudinal", re.compile(r"\blongitudinal (?:study|design|data|analysis)\b", re.I)),
    ("scale-development", re.compile(r"\bscale (?:development|validation)\b|\binstrument development\b|\bpsychometric\w*\b", re.I)),
    ("systematic-review", re.compile(r"\bsystematic (?:literature )?review\b|\bscoping review\b", re.I)),
    ("meta-analysis", re.compile(r"\bmeta.analysis\b|\bmeta.synthesis\b", re.I)),
    ("content-analysis", re.compile(r"\bcontent analysis\b", re.I)),
]


def infer_designs(title: str, abstract: str):
    """Multi-label design tags; explicit vocabulary only."""
    title_tags = [key for key, pattern in DESIGN_PATTERNS if pattern.search(title)]
    if title_tags:
        return title_tags
    return [key for key, pattern in DESIGN_PATTERNS if pattern.search(abstract)] if abstract else []


def strip_markup(raw: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw or ""))).strip()


def published_date(record: dict) -> str | None:
    """Use online publication when available, then Crossref 'published', then print."""
    for key in ("published-online", "published", "published-print"):
        parts = (record.get(key) or {}).get("date-parts") or []
        if not parts or not parts[0]:
            continue
        p = parts[0]
        try:
            value = dt.date(int(p[0]), int(p[1]) if len(p)>1 else 1, int(p[2]) if len(p)>2 else 1)
            return value.isoformat()
        except (ValueError, TypeError, OverflowError):
            pass
    return None


def classify(title: str, abstract: str):
    """Conservative rules, not an ML method classifier or validated coding."""
    matches = [key for key, pattern in METHOD_PATTERNS if pattern.search(title)]
    if not matches and abstract:
        matches = [key for key, pattern in METHOD_PATTERNS if pattern.search(abstract)]
    if "review" in matches:
        method = "review"
    elif "mixed" in matches or ("qualitative" in matches and "quantitative" in matches):
        method = "mixed"
    elif "qualitative" in matches:
        method = "qualitative"
    elif "quantitative" in matches:
        method = "quantitative"
    elif "conceptual" in matches:
        method = "conceptual"
    else:
        method = "unknown"
    confidence = "none" if method == "unknown" else "low" if len(matches)>1 else "tentative"
    return method, confidence


def clean_record(obj: dict):
    title = strip_markup((obj.get("title") or [""])[0])
    doi = (obj.get("DOI") or "").strip().lower()
    date = published_date(obj)
    if not title or not doi or not date or EXCLUDE.search(title):
        return None
    abstract = strip_markup(obj.get("abstract", ""))
    method, confidence = classify(title, abstract)
    return {
        "doi": doi,
        "title": title,
        "date": date,
        "method": method,
        "method_confidence": confidence,
        "designs": infer_designs(title, abstract),
        "abstract_present": bool(abstract),
        "source": "Crossref",
        "article_type": obj.get("type", "journal-article"),
    }


def request_json(url: str, *, attempts: int = 4) -> dict:
    headers = {"Accept": "application/json", "User-Agent": "ScienceEducationJournalExplorer/0.6 (academic research prototype; github.com)"}
    contact = os.environ.get("SEJE_CONTACT_EMAIL", "").strip()
    if contact:
        headers["User-Agent"] += f" mailto:{contact}"
    for n in range(attempts):
        try:
            with urlopen(Request(url, headers=headers), timeout=40) as response:
                return json.load(response)
        except (HTTPError, URLError, TimeoutError, ValueError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise
            if n == attempts - 1:
                raise RuntimeError(f"Crossref request failed after {attempts} attempts: {exc}") from exc
            delay = (2**n)*2
            print(f"  retry in {delay}s after: {exc}", file=sys.stderr)
            time.sleep(delay)
    raise AssertionError("unreachable")


def subtract_years(day: dt.date, years: int) -> dt.date:
    try:
        return day.replace(year=day.year-years)
    except ValueError:
        return day.replace(year=day.year-years, day=28)


def fetch_journal(issn: str, *, as_of: dt.date|None=None, max_pages: int=MAX_PAGES):
    end = as_of or dt.date.today()
    start = subtract_years(end, 10)
    base = f"https://api.crossref.org/journals/{quote(issn, safe='')}/works?"
    cursor = "*"
    seen = set()
    collected=[]
    for page in range(max_pages):
        params = {
            "filter": f"from-pub-date:{start.isoformat()},until-pub-date:{end.isoformat()},type:journal-article",
            "rows": str(ROWS),
            "cursor": cursor,
            "select": "DOI,title,published,published-online,published-print,abstract,type",
        }
        if os.environ.get('SEJE_CONTACT_EMAIL'):
            params['mailto']=os.environ['SEJE_CONTACT_EMAIL']
        result=request_json(base+urlencode(params))
        message=result.get('message') or {}
        items=message.get('items') or []
        print(f"  page {page+1}: {len(items)} Crossref records")
        for item in items:
            clean=clean_record(item)
            if clean and start.isoformat() <= clean['date'] <= end.isoformat() and clean['doi'] not in seen:
                seen.add(clean['doi'])
                collected.append(clean)
        if len(items) < ROWS:
            return sorted(collected,key=lambda a:(a['date'],a['doi']),reverse=True),start,end
        if not message.get('next-cursor'):
            raise RuntimeError(f'Crossref cursor missing after full page for {issn}; refusing incomplete data')
        cursor=message['next-cursor']
        time.sleep(.35)
    raise RuntimeError(f"Exceeded {max_pages} pages for {issn}; refusing incomplete 10-year data")


def fetch_with_fallback(journal: dict, *, max_pages: int = MAX_PAGES, previous_count: int = 0):
    """Crossref journal lookup accepts equivalent ISSNs. Only use a complete, nonempty response.
    Never silently replace an existing journal dataset with a severely smaller response.
    """
    errors = []
    for issn in dict.fromkeys([journal['issn'], *journal.get('issns', [])]):
        try:
            records, start, end = fetch_journal(issn, max_pages=max_pages)
            if not records:
                raise RuntimeError('Crossref returned no usable articles')
            if previous_count >= 30 and len(records) < previous_count * 0.8:
                raise RuntimeError(f'Unexpected drop from {previous_count} to {len(records)} records; retained prior data')
            return records, start, end, issn
        except Exception as exc:
            errors.append(f'{issn}: {exc}')
            print(f'  {issn} failed; trying alternate ISSN when available: {exc}', file=sys.stderr, flush=True)
    raise RuntimeError('; '.join(errors))


def atomic_json(filepath: Path, data: dict):
    temp=filepath.with_suffix('.json.tmp')
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temp.replace(filepath)


def main(argv=None) -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--journal',help='Only update one journal ID (otherwise all)')
    parser.add_argument('--max-pages',type=int,default=MAX_PAGES)
    args=parser.parse_args(argv)
    journals=json.loads((SITE_DATA/'journals.json').read_text(encoding='utf-8'))['journals']
    if args.journal:
        journals=[j for j in journals if j['id']==args.journal]
        if not journals: parser.error(f"Unknown journal: {args.journal}")
    failures=[];successes=[];run_at=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    for journal in journals:
        print(f"Fetching: {journal['name']} / {journal['issn']}",flush=True)
        try:
            target = SITE_DATA/'articles'/f"{journal['id']}.json"
            previous_count=0
            if target.exists():
                previous=json.loads(target.read_text(encoding='utf-8'))
                previous_count=len(previous.get('articles') or [])
            records,start,end,used_issn=fetch_with_fallback(journal,max_pages=args.max_pages,previous_count=previous_count)
            article_data={'journal_id':journal['id'],'updated_at':run_at,'window_start':start.isoformat(),'window_end':end.isoformat(),'source':'Crossref REST API','queried_issn':used_issn,'status':'complete-10y','article_count':len(records),'articles':records}
            target.parent.mkdir(parents=True,exist_ok=True)
            atomic_json(target,article_data)
            successes.append({'journal_id':journal['id'],'count':len(records),'queried_issn':used_issn})
            print(f"  saved {len(records)} unique articles")
        except Exception as exc:
            failures.append({'journal_id':journal['id'],'error':str(exc)})
            print(f"ERROR {journal['id']}: {exc}",file=sys.stderr)
        time.sleep(.5)
    atomic_json(SITE_DATA/'update-log.json',{'run_at':run_at,'successful':successes,'failed':failures,'sources':['https://api.crossref.org/']})
    print(f"Updated {len(successes)} journals; failed {len(failures)}. Existing datasets were retained for errors.")
    return 1 if failures else 0


if __name__=='__main__':
    raise SystemExit(main())
