import json, subprocess, re, sys, urllib.parse
from data import F
def intro(title):
    u="https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro=1&explaintext=1&format=json&redirects=1&titles="+title
    out=subprocess.run(["curl","-s","-A","onechart-research/1.0",u],capture_output=True,text=True).stdout
    try:
        d=json.loads(out); p=list(d["query"]["pages"].values())[0]
        return p.get("extract","") if "missing" not in p else None
    except Exception as e: return None
bad=[]
for k,lst in F.items():
    for y,l,t in lst:
        ex=intro(t)
        if ex is None: print("MISSING",k,y,l,t); continue
        yrs=[int(x) for x in re.findall(r"\b(19[789]\d|20[0-2]\d)\b",ex[:1500])]
        flag = "ok" if y in yrs else "CHECK"
        print(flag,k,y,l,"| years in intro:",sorted(set(yrs))[:8])
