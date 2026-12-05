from pathlib import Path as _Path
import os as _os
ROOT = _Path(_os.environ.get('ONECHART_ROOT', str(_Path(__file__).resolve().parents[1])))
import csv, json, collections, unicodedata, re, os, urllib.request
FD = str(ROOT / "fertility-data")
YEARS = list(range(2014, 2026))
hap = collections.defaultdict(dict); code = {}
for r in csv.DictReader(open('happiness.csv')):
    hap[r['entity']][int(r['year'])] = float(r['cantril_ladder_score']); code[r['entity']] = r['code']
wb = json.load(open(FD + '/countries_raw.json'))[1]; WB = {c['id']: c for c in wb}
pop = {p['countryiso3code']: p['value'] for p in json.load(open(FD + '/pop2024_raw.json'))[1] if p['value']}
rows = json.load(open('sunshine_rows.json'))
ALIAS = {"Cote d'Ivoire": 'Ivory Coast', 'Czechia': 'Czech Republic', 'Democratic Republic of Congo': 'Democratic Republic of the Congo'}
def norm(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())
CAP_OVERRIDE = {'Hong Kong': 'Hong Kong', 'Taiwan': 'Taipei', 'Congo': 'Brazzaville', 'South Africa': 'Pretoria', 'Bolivia': 'La Paz',
                'Netherlands': 'Amsterdam', 'Sri Lanka': 'Colombo', 'United States': 'Washington, D.C.', 'Ethiopia': 'Addis Abeba',
                'Tanzania': 'Dodoma', 'Kazakhstan': 'Astana', 'India': 'Delhi', 'Albania': 'Tirana', 'Ukraine': 'Kyiv'}
# capital not in list -> documented largest/major listed city
FALLBACK = {'Nigeria': 'Lagos', "Cote d'Ivoire": 'Abidjan', 'Benin': 'Cotonou', 'Switzerland': 'Zurich', 'Malawi': 'Blantyre', 'Honduras': None, 'Puerto Rico': 'San Juan', 'Canada': 'Toronto', 'Israel': 'Tel Aviv', 'United Arab Emirates': 'Dubai'}
by = collections.defaultdict(list)
for r in rows: by[norm(r['country'])].append(r)
by[norm('Hong Kong')] = [r for r in rows if r['city'] == 'Hong Kong']
by[norm('Congo')] = [r for r in rows if r['city'] == 'Brazzaville']
out = []; skipped = []
for ent in sorted(hap):
    iso = code[ent]
    if not iso or len(iso) != 3 or iso.startswith('OWID'): continue
    if not all(y in hap[ent] for y in YEARS): skipped.append((ent, 'happiness gap')); continue
    cand = by.get(norm(ALIAS.get(ent, ent)), [])
    if not cand: skipped.append((ent, 'no sunshine')); continue
    cap = CAP_OVERRIDE.get(ent) or (WB.get(iso, {}).get('capitalCity') or '')
    pick = [r for r in cand if norm(r['city']) == norm(cap) or (cap and norm(cap) in norm(r['city']))]
    basis = 'capital'
    if not pick:
        fb = FALLBACK.get(ent, 'MISSING')
        if fb is None: skipped.append((ent, 'only non-capital minor city')); continue
        if fb == 'MISSING': skipped.append((ent, f'capital {cap} not listed: ' + ','.join(r['city'] for r in cand))); continue
        pick = [r for r in cand if r['city'] == fb]; basis = 'largest listed city'
    r = pick[0]
    iso2 = (WB.get(iso, {}).get('iso2Code') or {'TWN': 'TW'}.get(iso, '')).lower()
    out.append(dict(name=ent, iso3=iso, iso2=iso2, city=r['city'], basis=basis, sun=r['year'], sun_ref=r['ref'], sun_url=r['url'],
                    hap=[hap[ent][y] for y in YEARS], pop=pop.get(iso) or {'TWN': 23.4e6}.get(iso)))
for o in out:
    fp = f"{FD}/flags/{o['iso2']}.png"
    if not os.path.exists(fp):
        try: urllib.request.urlretrieve(f"https://flagcdn.com/w160/{o['iso2']}.png", fp); print('flag dl', o['iso2'])
        except Exception as e: print('flag fail', o['iso2'], e)
json.dump(dict(years=YEARS, countries=out), open('processed.json', 'w'), indent=1, ensure_ascii=False)
print(len(out)); print(skipped)
for o in sorted(out, key=lambda o: o['sun']): print(f"{o['name']:28s} {o['city']:18s} {o['sun']:6.0f} {o['hap'][0]:.2f}->{o['hap'][-1]:.2f} {o['basis'][:7]} | {o['sun_ref'][:70]}")
