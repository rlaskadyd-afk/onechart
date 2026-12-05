from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[2])))

import json,re,collections
W=json.load(open(str(ROOT / "src/heisman-qb/winners.json")))
def grp(p):
    p=p.split('/')[0]
    if p=='QB': return 'QB'
    if p in('HB','RB','FB'): return 'RB'
    if p in('End','WR'): return 'REC'
    return 'DEF'
for w in W: w['g']=grp(w['pos']); w['pctf']=float(w['pct'].rstrip('%')) if w['pct'] else None
c=collections.Counter(w['g'] for w in W); print(len(W),c)
for lo,hi in((1935,1999),(2000,2025),(2001,2025),(1935,1969),(1970,1999)):
    s=[w for w in W if lo<=int(w['year'])<=hi]; print(lo,hi,len(s),collections.Counter(w['g'] for w in s))
for d in range(1930,2030,10):
    s=[w for w in W if d<=int(w['year'])<d+10]; print(d,len(s),collections.Counter(w['g'] for w in s))
print([ (w['year'],w['name'],w['pos']) for w in W if w['g'] in('REC','DEF')])
print(sorted([(w['pctf'],w['year'],w['name']) for w in W if w['pctf']],reverse=True)[:5])
print(collections.Counter(re.sub(r'\s*\(\d+\)','',w['school']) for w in W).most_common(8))
print(collections.Counter(w['cls'] for w in W)); print([(w['year'],w['name']) for w in W if w['cls'] in('Freshman',)])
print('last senior non', [(w['year'],w['name'],w['cls']) for w in W if int(w['year'])>=2015])
# streaks of QB
