P={'USD':45359,'JPY':7290379,'EUR':41881,'GBP':34916}
# name, cc, ticker, btc, cost, ccy, note
rows=[
("Strategy","US","MSTR",852500,75424,"USD"),
("Metaplanet","JP","3350",44000,15555717,"JPY"),
("SpaceX","US","SPCX",18712,35325,"USD"),
("Coinbase","US","COIN",17954,70118,"USD"),
("Tesla","US","TSLA",11509,33539,"USD"),
("Block","US","XYZ",9237,34492,"USD"),
("GD Culture Group","CN","GDC",7500,116720,"USD"),
("Boyaa Interactive","HK","0434",4495,68543,"USD"),
("OranjeBTC","BR","OBTC3",3950,101900,"USD"),
("Capital B","FR","ALCPB",3550,87746,"EUR"),
("The Smarter Web Co.","GB","SWC",2905,81234,"GBP"),
("DDC Enterprise","US","DDC",2899,78204,"USD"),
("Microcloud Hologram","CN","HOLO",2353,84000,"USD"),
("Nexon","JP","3659",1717,58226,"USD"),
("ZOOZ Power","IL","ZOOZ",1046,116539,"USD"),
("Ming Shing Group","HK","MSW",833,89250,"USD"),
("Aker","NO","AKER",754,53928,"USD"),
("Méliuz","BR","CASH3",605,103313,"USD"),
]
fx={'USD':1,'JPY':P['JPY']/P['USD'],'EUR':P['EUR']/P['USD'],'GBP':P['GBP']/P['USD']}
out=[]
tc=tv=0
for n,cc,t,b,c,ccy in rows:
    pct=P[ccy]/c-1
    cusd=c/fx[ccy]
    tc+=b*cusd; tv+=b*P['USD']
    out.append((n,cc,t,b,c,ccy,cusd,pct))
if __name__=='__main__':
    for r in out: print(f"{r[0]:22} {r[3]:>8} {r[4]:>10} {r[5]} usd={r[6]:,.0f} {r[7]*100:+.1f}%  pnl={r[3]*(45359-r[6])/1e9:+.2f}B")
    print('under',sum(r[7]<0 for r in out),'of',len(out)); print('cost',tc/1e9,'value',tv/1e9,'pnl',(tv-tc)/1e9, 'btc',sum(r[3] for r in out))
    print('mstr breakeven rise',75424/45359-1)
