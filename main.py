import json,os,sys,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode())
 with R.urlopen(q) as r:return json.load(r)
RE=0x0F0F0F0F;F0=0x01010101;M32=0xFFFFFFFF;RO=~RE&M32;F7=F0<<7
def UL(x):return ((x&RE&~F0)<<3|(x&RO)<<4)&M32
def UR(x):return ((x&RE)<<4|(x&RO&~F7)<<5)&M32
def DL(x):return (x&RO)>>4|((x&RE&~F0)>>5)
def DR(x):return ((x&RO&~F7)>>3)|((x&RE)>>4)
AD=(UL,UR,DL,DR);FU=AD[:2];FD=AD[2:]
MV=[];KV=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);c=min(f,7-f)+min(r,7-r)
 MV.append(100+7*r+2*c+(6 if r==0 else 0));KV.append(170+3*c)
def BL(x):return x.bit_length()-1
def ev(st):
 s=0;m=0;n=0
 for X,T,sg,mr,B in((st[0],MV,1,0,100),(st[1],KV,1,0,170),(st[2],MV,-1,1,100),(st[3],KV,-1,1,170)):
  while X:
   b=X&-X;X^=b;i=BL(b)
   s+=sg*T[31-i if mr else i];m+=sg*B;n+=1
 s+=m*(24-n)//40
 return s
def caps(st,s):
 if s=="b":mi,ki,e1,e2,fwd=0,1,2,3,FU
 else:mi,ki,e1,e2,fwd=2,3,0,1,FD
 men,king=st[mi],st[ki];out=[]
 def rec(B,q,isk,P):
  foe=B[e1]|B[e2];occ=sum(B);dirs=AD if isk else fwd;ext=False
  for f in dirs:
   mid=f(q)
   if mid&foe:
    land=f(mid)
    if land&~occ&M32:
     ext=True;li=BL(land);B3=list(B)
     B3[e1]&=~mid;B3[e2]&=~mid
     B3[ki if isk else mi]^=q
     cr=not isk and li//4==(7 if s=="b" else 0)
     B3[ki if (isk or cr) else mi]|=land
     if cr:out.append((tuple(P+[li]),tuple(B3)))
     else:rec(tuple(B3),land,isk,P+[li])
  if not ext and len(P)>1:out.append((tuple(P),B))
 for X,isk in((men,False),(king,True)):
  while X:
   q=X&-X;X^=q
   rec(st,q,isk,[BL(q)])
 return out
def quiet(st,s):
 emp=~sum(st)&M32;out=[]
 if s=="b":mi,ki,fwd,pr=0,1,FU,7
 else:mi,ki,fwd,pr=2,3,FD,0
 def one(X,src,dirs):
  while X:
   q=X&-X;X^=q;si=BL(q)
   for f in dirs:
    t=f(q)
    if t&emp:
     li=BL(t);B2=list(st);B2[src]^=q
     B2[ki if li//4==pr else src]|=t
     out.append(((si,li),tuple(B2)))
 one(st[mi],mi,fwd);one(st[ki],ki,AD)
 return out
TT={};ND=[0];LIM=16000;KL={}
class TO(Exception):pass
def srch(st,s,d,a,b,nc,ply):
 ND[0]+=1
 if ND[0]>LIM:raise TO
 if nc>=40:return 0
 bm,bk,wm,wk=st;emp=~sum(st)&M32
 if s=="b":men,king,foe,fd=bm,bk,wm|wk,FU
 else:men,king,foe,fd=wm,wk,bm|bk,FD
 cap=any(f(f(men)&foe)&emp for f in fd) or any(f(f(king)&foe)&emp for f in AD)
 k=None;tm=None;a0=a;b0=b
 if not cap:
  if d<=0:
   t2=fd[0](men)|fd[1](men)
   for f in AD:t2|=f(king)
   t2&=emp
   if not t2:return -99999
   return (ev(st) if s=="b" else -ev(st))+2*t2.bit_count()
  k=st+(s,);h=TT.get(k)
  if h is not None:
   tm=h[3]
   if h[0]>=d:
    if h[2]==0:return h[1]
    if h[2]==1:a=max(a,h[1])
    else:b=min(b,h[1])
    if a>=b:return h[1]
 ms=caps(st,s) if cap else quiet(st,s)
 if not ms:return -99999
 nd=d if cap else d-1;o="w" if s=="b" else "b";best=-10**9;bmv=None
 kk=KL.get(ply,())
 if cap:ms.sort(key=lambda t:(t[0]!=tm,-len(t[0])))
 else:ms.sort(key=lambda t:(0 if t[0]==tm else 1 if t[0] in kk else 2,t[0][-1]//4 not in(0,7)))
 for idx,(path,nst) in enumerate(ms):
  ncc=0 if cap else nc+1
  if idx==0:
   v=-srch(nst,o,nd,-b,-a,ncc,ply+1)
  else:
   v=-srch(nst,o,nd,-a-1,-a,ncc,ply+1)
   if a<v<b:v=-srch(nst,o,nd,-b,-a,ncc,ply+1)
  if v>best:best=v;bmv=path
  if best>a:a=best
  if a>=b:
   if not cap:KL[ply]=[path]+[p for p in kk if p!=path][:1]
   break
 if k is not None and len(TT)<1500000:TT[k]=(d,best,1 if best>=b0 else 2 if best<=a0 else 0,bmv)
 return best
def choose(pos):
 f=pos.split();v=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  if ch!=".":v["bBwW".index(ch)]|=1<<i
 st=tuple(v);s=f[1];nc=int(f[2]);o="w" if s=="b" else "b"
 cs=caps(st,s);ms=cs if cs else quiet(st,s)
 if len(ms)==1:return ms[0][0]
 ND[0]=0;best=ms[0]
 try:
  for d in range(64):
   a=-10**9;cur=best
   for m in ms:
    v=-srch(m[1],o,d-1,-10**9,-a,0 if cs else nc+1,1)
    if v>a:a=v;cur=m
   best=cur
 except TO:pass
 return best[0]
def nm(i):return "abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv="".join(nm(i) for i in choose(g["position"]))
  g=post("/move",{"game":g["game"],"move":mv})
