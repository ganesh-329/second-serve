# Karasuno receives first with Nagi at position 1; Fukurodani serves first with Bokuto at position 4.
# Side-outs alternate, so list the (Karasuno side-outs, Fukurodani side-outs) states a 17-25 set can pass through.
def npos(k): return (1-1-k)%6+1          # Nagi starts at 1
def bpos(f): return (4-1-f)%6+1          # Bokuto starts at 4
front=lambda p:p in (2,3,4)
states=[];k=f=0;serving='F'
states.append((k,f,serving))
for i in range(40):
    if serving=='F': k+=1; serving='K'
    else: f+=1; serving='F'
    states.append((k,f,serving))
for k,f,s in states:
    if k>17 or f>25: break
    if front(npos(k)):
        print(f"K side-outs {k}, F side-outs {f}, {'Karasuno' if s=='K' else 'Fukurodani'} serving: Nagi P{npos(k)}, Bokuto P{bpos(f)} {'FRONT' if front(bpos(f)) else 'back row'}")
