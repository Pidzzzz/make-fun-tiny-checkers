import json,os
from http.client import HTTPConnection as HC
from urllib.parse import urlsplit as US
Y=[i//4 for i in range(32)]
X=[(i%4)*2+(i//4)%2 for i in range(32)]
SQ=[chr(97+X[i])+str(Y[i]+1) for i in range(32)]
D=[(-1,-1),(1,-1),(-1,1),(1,1)]
def I(x,y):
 return y*4+x//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1
JM=[[(I(X[i]+a,Y[i]+b),I(X[i]+2*a,Y[i]+2*b)) for a,b in D] for i in range(32)]
PM=[6,10,10,6,4,6,6,4,6,10,10,6,10,14,14,10,14,18,18,14,20,26,26,20,30,36,36,30,0,0,0,0]
PK=[-6,-2,-2,-6,-2,2,2,-2,-2,4,4,-2,-2,6,6,-2,-2,6,6,-2,-2,4,4,-2,-2,2,2,-2,-6,-2,-2,-6]
T={};N=0;B=1
def R(p,s):
 return (0,1,2,3) if abs(p)==2 else ((2,3) if s>0 else (0,1))
def J(b,i,p,s,cp,pt,o):
 ex=0
 for d in R(p,s):
  m,l=JM[i][d]
  if l>=0 and b[m] and b[m]*s<0 and not b[l]:
   ex=1;sv=b[m];b[m]=0;b[i]=0
   cr=abs(p)==1 and Y[l] in (0,7)
   b[l]=2*s if cr else p
   if cr:o.append((pt+(l,),l,cp+(m,)))
   else:J(b,l,p,s,cp+(m,),pt+(l,),o)
   b[m]=sv;b[l]=0;b[i]=p
 if not ex and cp:o.append((pt,i,cp))
def G(b,s):
 c=[];o=[]
 for i in range(32):
  p=b[i]
  if p and p*s>0:
   J(b,i,p,s,(),(i,),c)
   for d in R(p,s):
    t=JM[i][d][0]
    if t>=0 and not b[t]:o.append(((i,t),t,()))
 return c or o
def A(b,m):
 o=b[m[0][0]];sv=[(c,b[c]) for c in m[2]];b[m[0][0]]=0
 for c in m[2]:b[c]=0
 b[m[1]]=2*o if abs(o)==1 and Y[m[1]] in (0,7) else o
 return (o,sv)
def U(b,m,u):
 b[m[1]]=0;b[m[0][0]]=u[0]
 for c,v in u[1]:b[c]=v
def E(b):
 return sum(100+PM[i] if p==1 else 290+PK[i] if p==2 else -(100+PM[31-i]) if p==-1 else -(290+PK[31-i]) if p else 0 for i,p in enumerate(b))
def O(b,ms,s,tm):
 def k(m):
  sc=1000000 if tm and (m[0],m[1],m[2])==tm else 0
  if m[2]:return sc+100000+1000*len(m[2])+16*sum(290 if abs(b[c])>1 else 100 for c in m[2])
  p=b[m[0][0]]
  return sc+(20000 if abs(p)==1 and Y[m[1]] in (0,7) else 0)+((PM[m[1]] if s>0 else PM[31-m[1]]) if abs(p)==1 else PK[m[1]])
 ms.sort(key=k,reverse=True)
def Q(b,s,a,be,pl,nc):
 global N;N+=1
 if N>B:raise TimeoutError
 if nc>=40:return 0
 ms=G(b,s)
 if not ms:return -99999+pl
 if not ms[0][2]:return s*E(b)
 O(b,ms,s,None);bs=-10**9
 for m in ms:
  u=A(b,m);v=-Q(b,-s,-be,-a,pl+1,0);U(b,m,u)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def S(b,s,d,a,be,pl,nc):
 global N;N+=1
 if N>B:raise TimeoutError
 if nc>=40:return 0
 if d<=0:return Q(b,s,a,be,pl,nc)
 k=(bytes(v+2 for v in b),s,d);e=T.get(k);tm=None
 if e:
  ed,ev,fl,tm=e
  if ed>=d:
   if fl==0:return ev
   if fl==1:a=max(a,ev)
   else:be=min(be,ev)
   if a>=be:return ev
 ms=G(b,s)
 if not ms:return -99999+pl
 O(b,ms,s,tm);bs=-10**9;bm=None;a0=a
 for m in ms:
  u=A(b,m);v=-S(b,-s,d-1,-be,-a,pl+1,0 if m[2] else nc+1);U(b,m,u)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:break
 if len(T)>80000:T.clear()
 T[k]=(d,bs,0 if a0<bs<be else (2 if bs<=a0 else 1),(bm[0],bm[1],bm[2]))
 return bs
def C(pos,lg):
 global N,B
 if len(lg)==1:return lg[0]
 f=pos.split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 b=[mp[c] for c in f[0]];s=1 if f[1]=='b' else -1;nc=int(f[2])
 ms=G(b,s);d2={''.join(SQ[i] for i in m[0]):m for m in ms}
 cd=[d2[x] for x in lg if x in d2] or ms
 n=sum(1 for v in b if v)
 B=26000 if n<=8 else 15000 if n<=12 else 10000 if n<=18 else 7500
 N=0;best=cd[0]
 try:
  for d in range(1,26):
   a=-10**9;bb=None;O(b,cd,s,None)
   for m in cd:
    u=A(b,m);v=-S(b,-s,d-1,-10**9,-a,1,0 if m[2] else nc+1);U(b,m,u)
    if v>a:a=v;bb=m
   if bb:best=bb;cd=[bb]+[m for m in cd if m!=bb]
   if N>B:break
 except TimeoutError:pass
 return ''.join(SQ[i] for i in best[0])
def main():
 u=US(os.environ["MAKEFUN_ENV_URL"]);cn=HC(u.hostname,u.port or 80)
 def post(pth,bo):
  nonlocal cn
  dt=json.dumps(bo).encode()
  for _ in range(2):
   try:
    cn.request("POST",pth,dt,{"Content-Type":"application/json"});r=cn.getresponse();return json.loads(r.read())
   except Exception:cn.close();cn=HC(u.hostname,u.port or 80)
  raise RuntimeError
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   g=post("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
if __name__=="__main__":main()
