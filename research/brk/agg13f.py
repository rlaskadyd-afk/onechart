import re,sys,json
from collections import defaultdict
def agg(p):
    x=open(p).read(); x=re.sub(r'<(/?)\w+:',r'<\1',x)
    v=defaultdict(float); s=defaultdict(float)
    for t in re.findall(r'<infoTable>(.*?)</infoTable>',x,re.S):
        g=lambda k: re.search(rf'<{k}>(.*?)</{k}>',t,re.S).group(1).strip()
        n=g('nameOfIssuer'); c=g('cusip')
        v[(n,c[:6])]+=float(g('value')); s[(n,c[:6])]+=float(re.search(r'<sshPrnamt>(.*?)</sshPrnamt>',t).group(1))
    return v,s
v3,s3=agg('q3.xml'); v2,s2=agg('q2.xml')
tot=sum(v3.values()); print('total',tot,'n',len(v3), 'q2 total',sum(v2.values()))
for k,val in sorted(v3.items(),key=lambda z:-z[1])[:25]:
    prev=s2.get(k,0); print(k, round(val/1e9,2),'B', round(100*val/tot,2),'%', 'sh',int(s3[k]),'prev',int(prev), 'chg%', round(100*(s3[k]-prev)/prev,1) if prev else 'NEW')
print('sold out:',[k for k in v2 if k not in v3])
