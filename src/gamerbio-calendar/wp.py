import sys, json, subprocess, io, re
import pandas as pd
def tables(title):
    out=subprocess.run(["curl","-s","-A","onechart-research/1.0","https://en.wikipedia.org/w/api.php?action=parse&prop=text&format=json&redirects=1&page="+title],capture_output=True,text=True).stdout
    h=json.loads(out)["parse"]["text"]["*"]
    return pd.read_html(io.StringIO(h))
if __name__=="__main__":
    t=sys.argv[1]; maxc=int(sys.argv[2]) if len(sys.argv)>2 else 4
    for i,df in enumerate(tables(t)):
        if df.shape[0]>3 and df.shape[1]>=2:
            print("== table",i,df.shape, [str(c)[:20] for c in df.columns][:6])
            print(df.iloc[:,:maxc].to_string(max_colwidth=34)[:3000])
