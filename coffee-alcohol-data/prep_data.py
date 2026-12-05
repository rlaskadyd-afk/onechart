"""Coffee vs Alcohol data prep. Sources:
 - FAOSTAT Food Balance Sheets, item 2630 'Coffee and products', element 645 'Food supply quantity (kg/capita/yr)'
   New-methodology FoodBalanceSheets only (2010-2024). The Historic FBS (1961-2013) uses a different method and jumps by
   up to +8 kg/person at the 2009->2010 seam (e.g. New Zealand 4.0 -> 11.7), so splicing would fake 'surges'; not used.
 - WHO GHO SA_0000001400 'Alcohol, recorded per capita (15+) consumption (litres of pure alcohol)', ALCOHOLTYPE_SA_TOTAL.
 - World Bank SP.POP.TOTL 2024 (bubble size + 2M population filter).
Coffee is shown as a centred 3-year mean of real annual FAO values (2-year at the 2010 and 2024 edges) to damp stock/trade noise.
Quality rules (documented, applied uniformly): drop coffee-producing countries (production >10% of domestic supply 2010-24,
FAO 'apparent consumption' is unreliable there) and series with a raw single-year jump >4 kg/person (re-export/stock artefacts)."""
import csv, json, collections, sys
Y0 = 2010; Y1 = 2024
iso = {r['country-code']: r['alpha-3'] for r in csv.DictReader(open('iso3166_all.csv'))}
el = collections.defaultdict(lambda: collections.defaultdict(dict))  # el[element][iso][year]
for tag, yrs in (('new', range(2010, 2030)),):
    for r in csv.DictReader(open(f'fao_coffee_{tag}.csv')):
        if r['Value'] == '': continue
        y = int(r['Year']); m = r['Area Code (M49)'].strip("'")
        if y in yrs and m in iso: el[r['Element Code']][iso[m]][y] = float(r['Value'])
COF = el['645']; PROD = el['5511']; DSUP = el['5301']
alc = collections.defaultdict(dict)
for x in json.load(open('gho_alc.json'))['value']:
    if x['Dim1'] == 'ALCOHOLTYPE_SA_TOTAL' and x['NumericValue'] is not None and x['SpatialDimType'] == 'COUNTRY':
        alc[x['SpatialDim']][x['TimeDim']] = x['NumericValue']
pop = {r['countryiso3code']: r['value'] for r in json.load(open('pop2024_raw.json'))[1] if r['date'] == '2024' and r['value']}
meta = {m['id']: m for m in json.load(open('countries_raw.json'))[1] if m['region']['id'] != 'NA'}
def sm(c, y):
    v = [COF[c][z] for z in (y - 1, y, y + 1) if z in COF[c] and Y0 <= z <= Y1]; return sum(v) / len(v)
keep, dropped = [], {}
for c in sorted(meta):
    if pop.get(c, 0) < 2e6: continue
    if not all(y in COF[c] for y in range(Y0, Y1 + 1)) or not all(y in alc[c] for y in range(Y0, Y1 + 1)): continue
    ps = sum(PROD[c].get(y, 0) for y in range(2010, 2025)); ds = sum(DSUP[c].get(y, 0) for y in range(2010, 2025))
    if ps > 0 and (ds <= 0 or ps / ds > 0.10): dropped[c] = 'coffee producer'; continue
    jumps = [abs(COF[c][y] - COF[c][y - 1]) for y in range(Y0 + 1, Y1 + 1)]
    if max(jumps) > 4: dropped[c] = f'jump {max(jumps):.1f}kg'; continue
    keep.append(c)
NAMES = {'KOR': 'South Korea', 'USA': 'USA', 'RUS': 'Russia', 'IRN': 'Iran', 'EGY': 'Egypt', 'TUR': 'Türkiye', 'GBR': 'UK', 'CZE': 'Czechia',
         'SVK': 'Slovakia', 'HKG': 'Hong Kong', 'ARE': 'UAE', 'BIH': 'Bosnia', 'DOM': 'Dominican Rep.', 'KGZ': 'Kyrgyzstan', 'LAO': 'Laos',
         'VNM': 'Vietnam', 'YEM': 'Yemen', 'SYR': 'Syria', 'MKD': 'N. Macedonia', 'COD': 'DR Congo', 'COG': 'Congo', 'GMB': 'Gambia',
         'VEN': 'Venezuela', 'PSE': 'Palestine', 'MDA': 'Moldova', 'TZA': 'Tanzania', 'CIV': "Côte d'Ivoire", 'CAF': 'C. African Rep.'}
rows = [{'iso3': c, 'iso2': meta[c]['iso2Code'], 'name': NAMES.get(c, meta[c]['name']), 'region': meta[c]['region']['value'].strip(),
         'pop2024': pop[c], 'coffee': [round(sm(c, y), 3) for y in range(Y0, Y1 + 1)], 'coffee_raw': [COF[c][y] for y in range(Y0, Y1 + 1)],
         'alcohol': [round(alc[c][y], 3) for y in range(Y0, Y1 + 1)]} for c in keep]
if __name__ == '__main__':
    print('kept', len(rows), 'dropped', len(dropped)); print(dropped)
    json.dump({'years': list(range(Y0, Y1 + 1)), 'countries': rows, 'dropped': dropped, 'doc': __doc__}, open('processed.json', 'w'), indent=0, ensure_ascii=False)
    with open('processed_long.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['iso3', 'name', 'year', 'coffee_kg_3yr_mean', 'coffee_kg_raw_fao', 'alcohol_litres_15plus_who'])
        for r in rows:
            for i, y in enumerate(range(Y0, Y1 + 1)): w.writerow([r['iso3'], r['name'], y, r['coffee'][i], r['coffee_raw'][i], r['alcohol'][i]])
    for r in sorted(rows, key=lambda r: -r['coffee'][-1]): print(r['iso3'], r['name'], r['coffee'][0], r['coffee'][-1], r['alcohol'][0], r['alcohol'][-1], int(r['pop2024'] / 1e6))
