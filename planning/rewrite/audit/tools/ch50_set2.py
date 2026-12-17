# ch50 set 2 (Karasuno 25-23, arc3.md:4881-4943). Every Karasuno order with Nagi at position 4 at the start
# ("front row for the first three rotations", arc3.md:4881), both first servers, every legal score path.
# Prose claims, as rallies (score when the rally starts):
#  quick lands (Hinata front, Karasuno win) "at 9-9, at 14-13, at 19-19" (4889); 14-13 can only be the score it made,
#  because Karasuno later win the 14-17 rally (block -> 15-17, 4891). 9-9 and 19-19 are tried both ways.
#  14-17: Tsukishima blocks (front) and Nagi is front (4891). 15-17 -> 15-18 (4893).
#  23-23 -> 24-23 (4897); 24-23: Karasuno serve (4899? "Karasuno served"), Nagi at position 2, Hinata front (blocks, "from the middle").
import itertools,sys
def pos(order,name,r): return (order.index(name)-r)%6+1
F=lambda p:p in (2,3,4)
def run(order,kfirst,q9,q19):
    quick={q9,(13,13),q19}
    checks={(q9[0]+1,q9[1]),(14,13),(15,17),(15,18),(q19[0]+1,q19[1]),(23,23),(24,23),(25,23)} | quick | {(14,17)}   # every named rally must be on the path
    states={(0,0,kfirst,0)}
    while states:
        nxt=set()
        for (k,s,ks,r) in states:
            sc=(k,s)
            if sc in quick and not F(pos(order,"Hinata",r)): continue
            if sc==(14,17) and not (F(pos(order,"Tsukishima",r)) and F(pos(order,"Nagi",r))): continue
            if sc==(24,23) and not (ks and pos(order,"Nagi",r)==2 and F(pos(order,"Hinata",r))): continue
            if sc==(25,23): return True
            for kw in (True,False):
                if sc in quick and not kw: continue
                if sc==(14,17) and not kw: continue
                if sc==(15,17) and kw: continue
                nk,ns=(k+1,s) if kw else (k,s+1)
                if nk>25 or ns>23 or (ns==23 and nk<23 and False): continue
                if any(a+b==nk+ns and (a,b)!=(nk,ns) for a,b in checks): continue
                nr=r+(1 if kw and not ks else 0)
                nxt.add((nk,ns,kw,nr%6))
        states=nxt
    return False
fits={}
for perm in itertools.permutations(["Tanaka","Hinata","Kageyama","Daichi","Tsukishima"]):
    order=[perm[0],perm[1],perm[2],"Nagi",perm[3],perm[4]]
    for kfirst in (True,False):
        for q9 in ((9,9),(8,9)):
            for q19 in ((19,19),(18,19)):
                if run(order,kfirst,q9,q19):
                    fits.setdefault(tuple(order),[]).append((kfirst,q9,q19))
opp=lambda o:abs(o.index("Hinata")-o.index("Tsukishima"))==3
setter_opp=lambda o:abs(o.index("Kageyama")-o.index("Nagi"))==3
print(len(fits),"Karasuno orders fit;",sum(opp(o) for o in fits),"of them with the middles opposite each other")
for o,v in fits.items(): print(" P1..P6 at start:",list(o),"middles opposite" if opp(o) else "", "| ways:",len(v))
note=("Daichi","Tsukishima","Tanaka","Nagi","Hinata","Kageyama")
print("Continuity note's order fits:", note in fits)
