"""Writes the December levels, quizzes #4–#23 (2026-12-12 … 2026-12-31), and extends the solo song list in
levels/catalog.json. The day files are the source of truth once written; this script is how they were made.

    python3 tools/make_december.py
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'december'))
import lib, solo
from lib import dump

cat = lib.load('catalog.json')
# fame = points for "name any song": the 1D list from quiz #1, the solo ones from quizzes #2 and #3
d1, d2, d3 = (lib.load(f'2026-12-{d:02d}.json') for d in (9, 10, 11))
lib.FAME.update({a['a']: a['pts'] for a in d1['questions'][0]['answers']})
solo_fame = {}
for q in (d2['questions'][4], d3['questions'][4]):
    for a in q['answers']:
        solo_fame.setdefault((a['a'], a['credit'].split(' · ')[0]), a['pts'])
lib.FAME.update(solo.extend(cat, solo_fame))
lib.CAT = cat

import importlib
days = {}
for name in ('d1', 'd2', 'd3', 'd4', 'd5'):
    if os.path.exists(os.path.join(lib.HERE, name + '.py')):
        days.update(importlib.import_module(name).days())

with open(os.path.join(lib.LV, 'catalog.json'), 'w', encoding='utf-8') as f:
    f.write(dump(cat) + '\n')
index = lib.load('index.json')
for n, (date, qs) in enumerate(sorted(days.items()), start=4):
    assert len(qs) == 5 and sorted(q['host'] for q in qs) == ['harry', 'liam', 'louis', 'niall', 'zayn'], date
    with open(os.path.join(lib.LV, date + '.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps({'quiz': n, 'date': date, 'questions': qs}, indent=1, ensure_ascii=False) + '\n')
    if date not in index['days']:
        index['days'].append(date)
index['days'].sort()
with open(os.path.join(lib.LV, 'index.json'), 'w', encoding='utf-8') as f:
    json.dump(index, f)
    f.write('\n')
print('wrote', len(days), 'days:', ', '.join(f"{d} ({sum(len(q['answers']) for q in qs)} answers)" for d, qs in sorted(days.items())))
