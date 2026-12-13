import json, math
def decode(p):
    i=0;la=ln=0;pts=[]
    while i<len(p):
        out=[]
        for k in range(2):
            s=r=0
            while True:
                b=ord(p[i])-63;i+=1;r|=(b&0x1f)<<s;s+=5
                if b<0x20:break
            out.append(~(r>>1) if r&1 else r>>1)
        la+=out[0];ln+=out[1];pts.append((la/1e5,ln/1e5))
    return pts
d=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'rift_track.json')))
RPTS=decode(d['poly'])
acc=0;RKM=[]
for v in d['kmd'].split(','):
    acc+=int(v);RKM.append(acc/10)
RELEV=[int(x) for x in d['elev'].split(',')]
def xy(lat,lon,lat0=63.9):
    return (lon*111320*math.cos(math.radians(lat0)), lat*110574)
def project(lat,lon,lo=0,hi=999):
    P=xy(lat,lon);best=(1e18,None)
    for i in range(len(RPTS)-1):
        if RKM[i+1]<lo or RKM[i]>hi: continue
        A=xy(*RPTS[i]);B=xy(*RPTS[i+1])
        dx,dy=B[0]-A[0],B[1]-A[1];L=dx*dx+dy*dy
        t=0 if L==0 else max(0,min(1,((P[0]-A[0])*dx+(P[1]-A[1])*dy)/L))
        Q=(A[0]+t*dx,A[1]+t*dy);dd=math.hypot(P[0]-Q[0],P[1]-Q[1])
        if dd<best[0]:best=(dd,RKM[i]+t*(RKM[i+1]-RKM[i]))
    return best
