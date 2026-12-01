import json as J,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
M=10**5
DS=((2,3),(0,1))
S=[[-1]*4 for _ in range(32)];P=[[-1]*4 for _ in range(32)]
A=[ord(c)-50 for c in'1:6:2221377469958<<9=@@<ABBB2221']
G=[ord(c)-50 for c in',25/285/28;58>;55;>85;82/582/52,']
for q in range(32):
 r=q//4
 f=(q%4)*2+r%2
 for d in range(4):
  a=d//2*2-1;b=d%2*2-1
  S[q][d]=(r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else -1
  P[q][d]=(r+2*a)*4+(f+2*b)//2 if 0<=r+2*a<8 and 0<=f+2*b<8 else -1
T={};I=[0]*512;O=0;L=0;X=0
def R(q,z,own,foe,kg,cap,pth,outs):
 mov=0
 kng=(kg>>q)&1
 ds=range(4) if kng else DS[z]
 for d in ds:
  mid=S[q][d]
  land=P[q][d]
  if mid<0 or land<0 or not (foe>>mid)&1 or (((own|foe)&~(1<<q))>>land)&1:continue
  mov=1
  nc=cap|1<<mid
  crn=0 if kng else 1 if (z==0 and land>27) or (z==1 and land<4) else 0
  if crn:outs.append(pth[0]|land<<5|nc<<11|1<<10)
  else:R(land,z,own,foe&~(1<<mid),kg,nc,pth+[land],outs)
 if not mov and len(pth)>1:outs.append(pth[0]|pth[-1]<<5|cap<<11)
def N(b,w,kg,z):
 own=b if z==0 else w
 foe=w if z==0 else b
 caps=[]
 m=own
 while m:
  q=(m&-m).bit_length()-1
  m^=m&-m
  R(q,z,own,foe,kg,0,[q],caps)
 if caps:return caps,1
 qui=[]
 m=own
 while m:
  q=(m&-m).bit_length()-1
  m^=m&-m
  kng=(kg>>q)&1
  ds=range(4) if kng else DS[z]
  for d in ds:
   t=S[q][d]
   if t<0 or ((b|w)>>t)&1:continue
   crn=0 if kng else 1 if (z==0 and t>27) or (z==1 and t<4) else 0
   qui.append(q|t<<5|crn<<10)
 return qui,0
def Y(b,w,kg,z,mv):
 fr,to,cap,crn=mv&31,mv>>5&31,mv>>11,mv>>10&1
 if z==0:b^=1<<fr|1<<to;w&=~cap
 else:w^=1<<fr|1<<to;b&=~cap
 kg&=~cap
 if (kg>>fr)&1:kg^=1<<fr|1<<to
 elif crn:kg|=1<<to
 return b,w,kg
def V(b,w,kg,z):
 s=0
 m=b|w
 while m:
  q=(m&-m).bit_length()-1
  m^=m&-m
  s+=(150+G[q] if (kg>>q)&1 else 100+A[q]) if (b>>q)&1 else -(150+G[31-q] if (kg>>q)&1 else 100+A[31-q])
 s+=s*(24-(b|w).bit_count())//96
 return s if z==0 else -s
def K(mv,tt,ply,z,kg):
 if mv==tt:return 1<<30
 cap=mv>>11
 if cap:
  return (1<<29)+cap.bit_count()*8+(cap&kg).bit_count()*4
 if I[ply*2]==mv:return (1<<27)+1
 if I[ply*2+1]==mv:return 1<<27
 return 0
def C(b,w,kg,z,qu,ply,dep,al,be):
 global O,X
 O+=1
 if L and O>=L:X=1;return 0
 if qu>=40 or ply>=400:return 0
 mv,cap=N(b,w,kg,z)
 if not mv:return -M+ply
 if dep<=0 and not cap:return V(b,w,kg,z)
 key=b|w<<32|kg<<64|z<<96|qu<<97
 e=T.get(key)
 tt=e[3] if e else 0
 if e and e[0]>=dep:
  v=e[2]
  if e[1]==0 or e[1]==1 and v>=be or e[1]==2 and v<=al:return v
 mv.sort(key=lambda m:-K(m,tt,ply,z,kg))
 a0=al
 best=-M-1
 bm=mv[0]
 for m in mv:
  nb,nw,nk=Y(b,w,kg,z,m)
  nq=0 if m>>11 else qu+1
  v=-C(nb,nw,nk,z^1,nq,ply+1,dep-1,-be,-al)
  if X:return 0
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m>>11 and not m>>10&1:
    I[ply*2+1]=I[ply*2]
    I[ply*2]=m
   break
 T[key]=(dep,2 if best<=a0 else 1 if best>=be else 0,best,bm)
 return best
def W(b,w,kg,z,qu):
 global O,L,X
 mv,cap=N(b,w,kg,z)
 if len(mv)==1:return mv[0]
 order=mv
 best=mv[0]
 for d in range(1,65):
  L=0 if d==1 else 8000
  X=0
  O=0
  al=-M-1
  res=[]
  for m in order:
   nb,nw,nk=Y(b,w,kg,z,m)
   nq=0 if m>>11 else qu+1
   v=-C(nb,nw,nk,z^1,nq,1,d-1,-M-1,-al)
   if X:break
   res.append((v,m))
   if v>al:al=v
  if X:break
  res.sort(key=lambda t:-t[0])
  order=[m for _,m in res]
  best=order[0]
  if res[0][0]>=M-500:break
 return best
def B(a,b):
 try:
  with U.urlopen(U.Request(E+a,data=J.dumps(b).encode())) as r:return J.load(r)
 except Exception:raise SystemExit
def Q(pos):
 q,s,qu=pos.split()
 b=w=kg=0
 for i,ch in enumerate(q):
  j="bBwW".find(ch)
  if j>=0:
   b|=1<<i if j<2 else 0
   w|=1<<i if j>1 else 0
   kg|=1<<i if j&1 else 0
 return b,w,kg,0 if s=='b' else 1,int(qu)
def Z(mv,legal):
 fr,to=mv&31,mv>>5&31
 for s in legal:
  p=[(ord(c)-97,ord(s[2*i+1])-49) for i,c in enumerate(s[::2])]
  if p[0][1]*4+p[0][0]//2==fr and p[-1][1]*4+p[-1][0]//2==to:return s
 return legal[0]
while True:
 g=B("/game",{})
 if g["status"]=="done":
  break
 while g["status"]=="your_move":
  b,w,kg,z,qu=Q(g["position"])
  g=B("/move",{"game":g["game"],"move":Z(W(b,w,kg,z,qu),g["legal_moves"])})
