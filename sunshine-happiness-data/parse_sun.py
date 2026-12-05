import re, json
t = open('sunshine_wiki.txt').read()
def clean(c):
    c = re.sub(r'<ref[^>]*/>', '', c); c = re.sub(r'<ref[^>]*>.*?</ref>', '', c, flags=re.S)
    if '|' in c and not c.strip().startswith('[['):
        # style="..." |value
        parts = re.split(r'\|(?![^\[]*\]\])(?![^{]*}})', c)
        c = parts[-1]
    c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
    c = re.sub(r'{{[^}]*}}', '', c)
    return c.strip().replace("'''", '').replace("''", '')
rows = []
section = None
for blk in re.split(r'\n\|-', t):
    m = re.findall(r'^==\s*([^=]+?)\s*==\s*$', blk, re.M)
    lines = [l for l in blk.split('\n') if l.startswith('|') and not l.startswith('|}') and not l.startswith('|+')]
    cells = []
    for l in lines:
        s = l[1:]
        if '||' in s: cells += s.split('||')
        else: cells.append(s)
    if len(cells) >= 15:
        vals = [clean(c) for c in cells]
        ref = ' '.join(re.findall(r'(?:title|publisher|website|work)=([^|}]+)', cells[15] if len(cells) > 15 else ''))
        url = re.findall(r'url=([^ |}]+)', cells[15] if len(cells) > 15 else '')
        try:
            yr = float(vals[14].replace(',', ''))
            rows.append(dict(section=section, country=vals[0], city=vals[1], year=yr, ref=ref[:200], url=url[0] if url else ''))
        except Exception as e: pass
    if m: section = m[-1]
json.dump(rows, open('sunshine_rows.json', 'w'), indent=0)
print(len(rows)); import collections
c = collections.Counter(r['country'] for r in rows); print(len(c)); print(sorted(c.items())[:400])
