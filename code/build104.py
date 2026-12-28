import math, json
def build(pts):
    raw=[]
    n=len(pts)
    for i in range(n):
        for j in range(i+1,n):
            d=abs(pts[i]-pts[j])
            if d>2+1e-9 or d<1e-9: continue
            mid=(pts[i]+pts[j])/2; h=math.sqrt(max(0,1-d*d/4)); perp=1j*(pts[j]-pts[i])/d
            for s in (1,-1): raw.append(mid+s*h*perp)
    # cluster duplicates within 1e-7 via grid hashing
    centers=[]; grid={}
    cell=1e-6
    for c in raw:
        gx,gy=int(math.floor(c.real/cell)),int(math.floor(c.imag/cell))
        found=None
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                for idx in grid.get((gx+dx,gy+dy),[]):
                    if abs(centers[idx]-c)<1e-7: found=idx;break
                if found is not None: break
            if found is not None: break
        if found is None:
            grid.setdefault((gx,gy),[]).append(len(centers)); centers.append(c)
    cpts=[]; inc=[[] for _ in range(n)]
    for ci,c in enumerate(centers):
        lst=[i for i,p in enumerate(pts) if abs(abs(p-c)-1)<1e-7]
        cpts.append(lst)
    keep=[ci for ci,l in enumerate(cpts) if len(l)>=3]
    remap={ci:k for k,ci in enumerate(keep)}
    for ci in keep:
        for i in cpts[ci]: inc[i].append(remap[ci])
    return [centers[ci] for ci in keep],[cpts[ci] for ci in keep],inc

def export(name,pts,coords):
    clist,cpts,inc=build(pts)
    print(name,'universe',len(pts),'centers>=3',len(clist),'inc/pt',round(sum(map(len,inc))/len(pts),2),'maxinc',max(map(len,cpts)))
    with open(f'/home/hatch/workspace/erdos-research/ah1-work/inc_{name}.txt','w') as f:
        f.write(f'{len(pts)} {len(clist)}\n')
        for lst in inc: f.write(str(len(lst))+' '+' '.join(map(str,lst))+'\n')
    with open(f'/home/hatch/workspace/erdos-research/ah1-work/coords_{name}.json','w') as f:
        json.dump(coords,f)

alpha=complex(.5,math.sqrt(3)/2)
export('square5',[complex(i/5,j/5) for j in range(-8,9) for i in range(-8,9)],
       [[i,j] for j in range(-8,9) for i in range(-8,9)])
export('tri3',[(u+v*alpha)/3 for v in range(-12,13) for u in range(-12,13)],
       [[u,v] for v in range(-12,13) for u in range(-12,13)])
export('rect6',[complex(i/6,math.sqrt(3)*j/6) for j in range(-9,10) for i in range(-18,19)],
       [[i,j] for j in range(-9,10) for i in range(-18,19)])
# denser square spacing 1/6? representations 36=0+36 only; 1/7:49=0+49,? 49-... no. 1/10:100=0+100,36+64,60? many
export('square10',[complex(i/10,j/10) for j in range(-12,13) for i in range(-12,13)],
       [[i,j] for j in range(-12,13) for i in range(-12,13)])
