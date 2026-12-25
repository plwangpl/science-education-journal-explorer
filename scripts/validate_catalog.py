#!/usr/bin/env python3
"""Validate the v0.6 catalog, front-end seed and any existing article files."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'data/journals.json').read_text())
journals=data['journals']
assert len(journals)==35, 'v0.6 requires 35 unique journals'
assert len({j['id'] for j in journals})==35
cats={'core','discipline','stem','environment','informal','technology','teacher'}
def valid_issn(i):
    if not re.fullmatch(r'\d{4}-\d{3}[\dX]',i):return False
    return sum((10 if c=='X' else int(c))*(8-n) for n,c in enumerate(i.replace('-','')))%11==0
for j in journals:
    assert j['category'] in cats and j['issn'] in j['issns']
    assert all(valid_issn(i) for i in j['issns']),j['id']
    assert j['website'].startswith('https://') and j['scope_url'].startswith('https://')
    m=j['metrics']
    for key,source,year in [('jif','jif_source_url','jif_year'),('jcr_quartile','jcr_source_url','jcr_year'),('citescore','citescore_source_url','citescore_year'),('sjr_quartile','sjr_source_url','sjr_year')]:
        if m.get(key) is not None:
            assert m.get(source,'').startswith('https://') and m.get(year), (j['id'],key)
    for key in ('jcr_quartile','scopus_quartile','sjr_quartile'):
        assert m.get(key) in (None,'Q1','Q2','Q3','Q4')
    for rank,cat in [('jcr_rank','jcr_category'),('scopus_rank','scopus_category'),('sjr_rank','sjr_category')]:
        if m.get(rank):
            assert m.get(cat), (j['id'],rank)
            x,y=map(int,m[rank].split('/'))
            assert 0<x<=y
    path=ROOT/'data/articles'/f"{j['id']}.json"
    if path.exists():
        a=json.loads(path.read_text())
        assert a['journal_id']==j['id'] and isinstance(a['articles'],list)
seed=(ROOT/'assets/seed.js').read_text().strip()
assert seed.startswith('window.SEJE_JOURNALS = ')
assert json.loads(seed[len('window.SEJE_JOURNALS = '):-1])==journals
print('Catalog: 35 journals, identifiers, source fields and frontend seed validated.')
