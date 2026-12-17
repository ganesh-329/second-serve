# Every legal score path from 7-7 (Karasuno serving, Nagi at position 1) through the book's ch48 checkpoints.
# State: (k, s, server, krot, srot); krot/srot = side-outs won mod 6. Reports Shinzen's rotation shift whenever Nagi serves at 23-23.
checks={(9,9),(13,13),(15,15),(18,18),(21,21)}
fixed=[(22,21),(22,22),(22,23),(23,23)]
states={(7,7,'K',0,0)}
def step(st,w):
    k,s,sv,kr,sr=st
    if w=='K':
        return (k+1,s,'K',(kr+(sv!='K'))%6,sr)
    return (k,s+1,'S',kr,(sr+(sv!='S'))%6)
# free rallies to 21-21 honouring checkpoints
frontier=states; done=set()
while frontier:
    nxt=set()
    for st in frontier:
        k,s=st[0],st[1]
        if (k,s)==(21,21): done.add(st); continue
        for w in 'KS':
            n=step(st,w); nk,ns=n[0],n[1]
            if nk>21 or ns>21: continue
            # must pass through each checkpoint at that total
            ok=all(not(nk+ns==a+b and (nk,ns)!=(a,b)) for a,b in checks)
            if ok: nxt.add(n)
    frontier=nxt
res=set()
for st in done:
    cur=st
    for (a,b) in fixed:
        w='K' if a>cur[0] else 'S'
        cur=step(cur,w)
    if cur[2]=='K' and cur[3]==0:
        res.add(cur[4])
print("paths reaching 23-23 with Nagi serving: Shinzen rotation shift since 6-7 =", sorted(res))
