import csv, json, os, urllib.request, collections
Y0, Y1 = 1990, 2024
def load(f, col):
    d = collections.defaultdict(dict)
    for r in csv.DictReader(open(f)):
        if r['Code'] and not r['Code'].startswith('OWID') and r[col] != '': d[r['Code']][int(r['Year'])] = float(r[col])
    return d
M = load('meat-supply-per-person.csv', 'Per capita consumption of meat')
F = load('fish-and-seafood-consumption-per-capita.csv', 'Fish and seafood supply per person')
P = load('population.csv', 'Population')
NM = {r['Code']: r['Entity'] for r in csv.DictReader(open('meat-supply-per-person.csv'))}
wb = {c['id']: c for c in json.load(open('wb_countries.json'))[1] if c['region']['value'].strip() != 'Aggregates'}
SHORT = {'United States': 'USA', 'United Kingdom': 'UK', 'South Korea': 'South Korea', 'Democratic Republic of Congo': 'DR Congo', 'Bosnia and Herzegovina': 'Bosnia & Herz.', 'Dominican Republic': 'Dominican Rep.', 'Central African Republic': 'Central African Rep.', 'United Arab Emirates': 'UAE', "Cote d'Ivoire": "Côte d'Ivoire", 'Trinidad and Tobago': 'Trinidad & Tobago'}
out = []
years = list(range(Y0, Y1 + 1))
for c in sorted(M):
    if c not in F or c not in wb: continue
    if not all(y in M[c] and y in F[c] for y in years): continue
    pop = P.get(c, {}).get(Y1) or P.get(c, {}).get(2023)
    if not pop or (pop < 2e6 and c not in ('ISL',)): continue
    iso2 = wb[c]['iso2Code'].lower()
    out.append(dict(iso3=c, iso2=iso2, name=SHORT.get(NM[c], NM[c]), pop=pop, meat=[round(M[c][y], 3) for y in years], fish=[round(F[c][y], 3) for y in years]))
os.makedirs('flags', exist_ok=True)
for r in out:
    p = f"flags/{r['iso2']}.png"
    if not os.path.exists(p):
        src = f"../fertility-data/flags/{r['iso2']}.png"
        if os.path.exists(src): open(p, 'wb').write(open(src, 'rb').read())
        else:
            req = urllib.request.Request(f"https://flagcdn.com/w160/{r['iso2']}.png", headers={'User-Agent': 'Mozilla/5.0'})
            open(p, 'wb').write(urllib.request.urlopen(req, timeout=20).read())
json.dump(dict(years=years, countries=out), open('processed.json', 'w'))
print(len(out))
import statistics as st
for k in ('meat', 'fish'):
    for yi in (0, -1): print(k, years[yi], 'median', round(st.median(r[k][yi] for r in out), 1))
