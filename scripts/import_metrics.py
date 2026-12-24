#!/usr/bin/env python3
"""Safely import manually verified annual journal metrics from a CSV.

CSV must include journal ID and official source URL for any nonempty JCR/Scopus metric.
Example: python scripts/import_metrics.py verified_metrics.csv
"""
import argparse
import csv
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
KEYS=['jif','jif_year','jcr_quartile','jcr_category','jcr_rank','citescore','citescore_year','scopus_quartile','scopus_category','scopus_percentile']
NUMERICS=['jif','citescore','scopus_percentile']

def import_file(csv_path):
    file=ROOT/'data/journals.json'
    data=json.loads(file.read_text(encoding='utf-8'))
    lookup={j['id']:j for j in data['journals']}
    with open(csv_path,newline='',encoding='utf-8-sig') as fh:
        rows=list(csv.DictReader(fh))
    changed=0; seen=set()
    for row in rows:
        id=(row.get('id') or '').strip()
        if id not in lookup: raise ValueError(f'Unknown journal ID: {id!r}')
        if id in seen: raise ValueError(f'Duplicate journal ID: {id}')
        seen.add(id)
        metrics={k:(row.get(k) or '').strip() for k in KEYS}
        if not any(metrics.values()): continue
        source=(row.get('metric_source_url') or '').strip()
        checked=(row.get('checked_on') or '').strip()
        if urlparse(source).scheme!='https' or not urlparse(source).netloc:
            raise ValueError(f'{id}: metric_source_url must be an HTTPS URL')
        if not checked: raise ValueError(f'{id}: checked_on date required')
        date.fromisoformat(checked)
        for k in NUMERICS:
            if metrics[k] and float(metrics[k])<0: raise ValueError(f'{id}: {k} must be nonnegative')
        for k in ('jif_year','citescore_year'):
            if metrics[k] and not (2000<=int(metrics[k])<=date.today().year): raise ValueError(f'{id}: bad {k}')
        if (metrics['jif'] or metrics['jcr_quartile'] or metrics['jcr_rank']) and not metrics['jif_year']:
            raise ValueError(f'{id}: JCR metrics require jif_year')
        if (metrics['citescore'] or metrics['scopus_quartile'] or metrics['scopus_percentile']) and not metrics['citescore_year']:
            raise ValueError(f'{id}: Scopus metrics require citescore_year')
        for key in ('jcr_quartile','scopus_quartile'):
            if metrics[key] and metrics[key] not in ('Q1','Q2','Q3','Q4'):
                raise ValueError(f'{id}: invalid {key}')
        metrics={k:v if v else None for k,v in metrics.items()}
        metrics.update(source_url=source,checked_on=checked)
        lookup[id]['metrics']={**lookup[id].get('metrics',{}), **metrics}
        lookup[id]['metrics_status']='verified manually'
        changed+=1
    if not changed:
        print('No nonempty metrics rows; unchanged.')
        return
    # Write only after ALL rows validate.
    txt=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    file.write_text(txt,encoding='utf-8')
    (ROOT/'assets/seed.js').write_text('window.SEJE_JOURNALS = '+json.dumps(data['journals'],ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
    print(f'Imported verified metric fields for {changed} journal(s).')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv_path',type=Path)
    import_file(p.parse_args().csv_path)
