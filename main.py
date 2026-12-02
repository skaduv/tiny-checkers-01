import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL unset")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(e.read().decode())
NM=[];JP=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1)
 n=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  def ix(a,b):return a*4+b//2 if 0<=a<8 and 0<=b<8 else -1
  n.append(ix(r+dr,f+df));j.append(ix(r+2*dr,f+2*df))
 NM.append(n);JP.append(j)
def gen(B,s):
 own="bB" if s=="b" else "wW";foe="wW" if s=="b" else "bB"
 fw=(0,1) if s=="b" else (2,3);caps=[]
 for i in range(32):
  p=B[i]
  if p not in own:continue
  ds=range(4) if p in "BW" else fw
  st=[[B[:],i,[i]]]
  while st:
   bd,pos,path=st.pop();ext=False
   for d in ds:
    m=NM[pos][d];l=JP[pos][d]
    if m>=0 and l>=0 and bd[m] in foe and bd[l]==".":
     ext=True;nb=bd[:];nb[pos]=".";nb[m]="."
     cr=p in "bw" and l//4==(7 if s=="b" else 0)
     nb[l]=p.upper() if cr else p
     if cr:caps.append((path+[l],nb,True))
     else:st.append([nb,l,path+[l]])
   if not ext and len(path)>1:caps.append((path,bd,True))
 if caps:return caps
 out=[]
 for i in range(32):
  p=B[i]
  if p not in own:continue
  ds=range(4) if p in "BW" else fw
  for d in ds:
   n=NM[i][d]
   if n>=0 and B[n]==".":
    nb=B[:];nb[i]=".";nb[n]=p.upper() if p in "bw" and n//4==(7 if s=="b" else 0) else p
    out.append(([i,n],nb,False))
 return out
def ev(B):
 s=0
 for i in range(32):
  p=B[i]
  if p==".":continue
  r=i//4;f=(i%4)*2+(r&1);c=4 if 2<=f<=5 and 3<=r<=4 else 0
  if p=="b":s+=100+6*r+c+(4 if r==0 else 0)
  elif p=="w":s-=100+6*(7-r)+c+(4 if r==7 else 0)
  elif p=="B":s+=170+c
  else:s-=170+c
 return s
TT={};ND=[0];LIM=16000
class TO(Exception):pass
def srch(B,s,d,a,b,nc):
 ND[0]+=1
 if ND[0]>LIM:raise TO
 if nc>=40:return 0
 ms=gen(B,s)
 if not ms:return -99999
 cap=ms[0][2]
 if d<=0 and not cap:return (ev(B) if s=="b" else -ev(B))+2*len(ms)
 k=None;tm=None;a0=a;b0=b
 if not cap:
  k=("".join(B),s);h=TT.get(k)
  if h is not None:
   tm=h[3]
   if h[0]>=d:
    if h[2]==0:return h[1]
    if h[2]==1:a=max(a,h[1])
    else:b=min(b,h[1])
    if a>=b:return h[1]
 nd=d if cap else d-1;o="w" if s=="b" else "b";best=-10**9;bm=None
 if cap:ms.sort(key=lambda t:-len(t[0]))
 else:ms.sort(key=lambda t:(0 if tuple(t[0])==tm else 1,0 if t[0][-1]//4 in(0,7) else 1))
 for path,nb,c in ms:
  v=-srch(nb,o,nd,-b,-a,0 if c else nc+1)
  if v>best:best=v;bm=tuple(path)
  if best>a:a=best
  if a>=b:break
 if k is not None:TT[k]=(d,best,1 if best>=b0 else 2 if best<=a0 else 0,bm)
 return best
def choose(pos):
 f=pos.split();B=list(f[0]);s=f[1];nc=int(f[2]);o="w" if s=="b" else "b"
 ms=gen(B,s)
 if len(ms)==1:return ms[0][0]
 ND[0]=0;best=ms[0]
 try:
  for d in range(1,64):
   ms.sort(key=lambda m:m!=best)
   a=-10**9;cur=best
   for m in ms:
    v=-srch(m[1],o,d-1,-10**9,-a,0 if m[2] else nc+1)
    if v>a:a=v;cur=m
   best=cur
   if ND[0]>LIM:break
 except TO:pass
 return best[0]
def nm(i):return "abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv="".join(nm(i) for i in choose(g["position"]))
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
