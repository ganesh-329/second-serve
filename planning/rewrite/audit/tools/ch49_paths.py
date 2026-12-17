# ch49 Karasuno vs Nekoma: search every score path through the book's scores, with the cyclic orders from the
# ch49 Continuity note (arc3.md:4764), and test the prose's front/back-row claims. Karasuno score first.
import sys
K=["Tanaka","Tsukishima","Kageyama","Hinata","Daichi","Nagi"]          # P1..P6 at start (Nagi middle back, arc3.md:4493)
NCYC=["Kai","Lev","Kuroo","Yamamoto","Kenma","Fukunaga"]
def pos(order,name,r): return (order.index(name)-r)%6+1               # r = side-outs won so far
front=lambda p:p in (2,3,4)
use_note_servers = "note" in sys.argv[1:]
DROP9 = True  # the prose does not say who served at 9-12; only the note does
NAGISOFT = "nagisoft" in sys.argv[1:]  # Nagi's 21-21 roll may be a back-row attack
SOFT = "soft" in sys.argv[1:]   # soft: wing hitters (Yamamoto) may be back-row attackers; only explicit row words, quicks and blocks bind
# book scores in order (each is the score after a rally, or a checkpoint)
# scores the PROSE gives (arc3.md:4509-4689); the note's extra scores (3-0, 3-1, 5-1, 14-12, 22-21) are left out
checkpoints=[(5,7),(5,8),(9,12),(10,12),(14,15),(15,15),(16,15),(17,16),(17,17),(21,21),(23,23),(24,23),(24,24),(24,25),(24,26)]
def constraints(score,kr,nr,ksrv,N):
    kp=lambda n:pos(K,n,kr); np_=lambda n:pos(N,n,nr)
    if score[0]+score[1]==3 and not (SOFT or np_("Yamamoto") in (2,3,4)): return False   # 4th rally: Yamamoto from the left (soft)
    if score[0]+score[1]==3 and np_("Kai") in (2,3,4): return False                      # 4th rally: Kenma sets Kai from the back row
    c={
     (99,99):  np_("Kai") not in (2,3,4) and (SOFT or np_("Yamamoto") in (2,3,4)),  # 4th rally: Yamamoto from left (soft), Kai from the back row
     (9,12): kp("Nagi") not in (2,3,4) and (SOFT or np_("Yamamoto") in (2,3,4)) and (DROP9 or not ksrv),
     (14,15):np_("Kenma") in (2,3,4),
     (16,15):kp("Nagi") not in (2,3,4) and kp("Daichi") not in (2,3,4),
     (17,16):(SOFT or np_("Yamamoto") in (2,3,4)),
     (21,21):(NAGISOFT or kp("Nagi") in (2,3,4)) and np_("Kuroo") in (2,3,4) and np_("Fukunaga") not in (2,3,4),
     (23,23):kp("Tsukishima") in (2,3,4) and np_("Kuroo") in (2,3,4) and (SOFT or np_("Yamamoto") in (2,3,4)),
     (24,23):ksrv and kp("Nagi") not in (2,3,4) and np_("Kuroo") in (2,3,4) and kp("Tsukishima") in (2,3,4),
     (24,24):(not ksrv) and (SOFT or np_("Yamamoto") in (2,3,4)) and kp("Tsukishima") in (2,3,4),
     (24,25):np_("Kenma") in (2,3,4) and kp("Nagi") not in (2,3,4),
    }
    if use_note_servers:
        c[(21,21)] = c[(21,21)] and (not ksrv) and np_("Fukunaga")==1
        c[(24,23)] = c[(24,23)] and kp("Tanaka")==1
        c[(15,15)] = kp("Tsukishima")==1 and ksrv
        c[(10,12)] = kp("Tanaka")==1 and ksrv
    return c.get(score,True)
results=[]
for off in range(6):
    N=NCYC[off:]+NCYC[:off]
    if pos(N,"Kenma",0) in (2,3,4): continue                              # Kenma back row at the start (arc3.md:4491)
    # state: (k,s,ksrv,kr,nr); Nekoma serve first, so Karasuno's first side-out moves them on
    states={(0,0,False,0,0)}; idx=0; ok=True; failed_at=None
    while states:
        nxt=set()
        for (k,s,ksrv,kr,nr) in states:
            if not constraints((k,s),kr,nr,ksrv,N): continue
            if (k,s)==(24,26): results.append((off,N)); break
            for kw in (True,False):
                nk,ns=(k+1,s) if kw else (k,s+1)
                nkr=kr+(1 if kw and not ksrv else 0); nnr=nr+(1 if (not kw) and ksrv else 0)
                # must hit each checkpoint whose total equals the new total
                bad=False
                for a,b in checkpoints:
                    if a+b==nk+ns and (a,b)!=(nk,ns): bad=True
                if bad or nk>24 or ns>26: continue
                nxt.add((nk,ns,kw,nkr%6,nnr%6))
        if not nxt and not any(r[0]==off for r in results): failed_at=max(((k,s) for k,s,*_ in states),default=None)
        states=nxt
    print("Nekoma P1..P6 at start:",N,"->","FITS" if any(r[0]==off for r in results) else f"no path (last scores reached {failed_at})")
