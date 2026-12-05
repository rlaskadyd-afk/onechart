import json, collections, csv, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
meta = json.load(open('countries_raw.json'))[1]
C = {m['id']: m for m in meta if m['region']['id'] != 'NA'}
def load(f):
    out = collections.defaultdict(dict)
    for r in json.load(open(f))[1]:
        if r['countryiso3code'] in C and r['value'] is not None: out[r['countryiso3code']][int(r['date'])] = r['value']
    return out
T = load('tfr_raw.json'); G = load('gdp_raw.json'); P = load('pop2024_raw.json')
Y0, Y1 = 1990, 2024
keep = [c for c in C if all(y in T[c] and y in G[c] for y in range(Y0, Y1 + 1)) and P[c].get(2024, 0) >= 1e6]
NAMES = {'KOR': 'South Korea', 'USA': 'USA', 'RUS': 'Russia', 'IRN': 'Iran', 'EGY': 'Egypt', 'TUR': 'Türkiye', 'COD': 'DR Congo',
         'COG': 'Congo', 'GBR': 'UK', 'LAO': 'Laos', 'KGZ': 'Kyrgyzstan', 'SVK': 'Slovakia', 'HKG': 'Hong Kong', 'GMB': 'Gambia',
         'VNM': 'Vietnam', 'YEM': 'Yemen', 'CIV': "Côte d'Ivoire", 'PSE': 'Palestine', 'MKD': 'N. Macedonia', 'CZE': 'Czechia',
         'SYR': 'Syria', 'BHS': 'Bahamas', 'FSM': 'Micronesia', 'PRI': 'Puerto Rico', 'ARE': 'UAE', 'TZA': 'Tanzania', 'BIH': 'Bosnia',
         'CAF': 'C. African Rep.', 'DOM': 'Dominican Rep.', 'PNG': 'Papua New Guinea', 'TLS': 'Timor-Leste', 'SWZ': 'Eswatini'}
rows = []
for c in sorted(keep):
    rows.append({'iso3': c, 'iso2': C[c]['iso2Code'], 'name': NAMES.get(c, C[c]['name']), 'region': C[c]['region']['value'],
                 'pop2024': P[c][2024], 'tfr': [T[c][y] for y in range(Y0, Y1 + 1)], 'gdp': [G[c][y] for y in range(Y0, Y1 + 1)]})
json.dump({'years': list(range(Y0, Y1 + 1)), 'countries': rows,
           'source': 'World Bank WDI: SP.DYN.TFRT.IN, NY.GDP.PCAP.PP.KD (constant 2021 intl $), SP.POP.TOTL; lastupdated 2026-11-11'},
          open('processed.json', 'w'), indent=0)
with open('processed_long.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['iso3', 'name', 'year', 'fertility', 'gdp_pc_ppp_2021'])
    for r in rows:
        for i, y in enumerate(range(Y0, Y1 + 1)): w.writerow([r['iso3'], r['name'], y, r['tfr'][i], r['gdp'][i]])
print('countries', len(rows))
os.makedirs('flags', exist_ok=True)
def dl(r):
    p = f"flags/{r['iso2'].lower()}.png"
    if os.path.exists(p) and os.path.getsize(p) > 100: return r['iso2'], True
    try:
        req = urllib.request.Request(f"https://flagcdn.com/w160/{r['iso2'].lower()}.png", headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=20).read()); return r['iso2'], True
    except Exception as e: return r['iso2'], str(e)
with ThreadPoolExecutor(16) as ex:
    res = list(ex.map(dl, rows))
print('failed', [x for x in res if x[1] is not True])
def q(t, g): return ('Rich & ' + ('growing' if t > 2.1 else 'shrinking')) if g >= 25000 else ('Young & booming' if t > 2.1 else 'Old before rich')
for yi, y in ((0, 1990), (34, 2024)):
    print(y, collections.Counter(q(r['tfr'][yi], r['gdp'][yi]) for r in rows))
OECD = 'AUS AUT BEL CAN CHL COL CRI CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ISR ITA JPN KOR LVA LTU LUX MEX NLD NZL NOR POL PRT SVK SVN ESP SWE CHE TUR GBR USA'.split()
print('OECD top TFR 2024', sorted([(round(r['tfr'][34], 3), r['name']) for r in rows if r['iso3'] in OECD], reverse=True)[:4])
print('<1.1 2024', sorted([(round(r['tfr'][34], 3), r['name'], round(r['gdp'][34])) for r in rows if r['tfr'][34] < 1.1]))
print('India 2024 rank etc', [(r['tfr'][30], r['tfr'][34]) for r in rows if r['iso3']=='IND'])
