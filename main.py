import json as J,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
M=10**5
K=150
R=1,1,-1,-1
D=-1,1,-1,1
S=[-1]*128
P=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a,b=r+R[d],f+D[d]
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+b//2
  a+=R[d];b+=D[d]
  if 0<=a<8 and 0<=b<8:P[q*4+d]=a*4+b//2
N=[ord(c)-50 for c in'1:6:2221377469958<<9=@@<ABBB2221']
G=[ord(c)-50 for c in',25/285/28;58>;55;>85;82/582/52,']
C=4026531840,15
def j(s,q,y,f,l,o,t,T,v,z):
 a=0
 for d in range(f,l+1):
  w=P[q*4+d]
  if w<0 or(o>>w)&1:continue
  x=S[q*4+d]
  if not(t>>x)&1:continue
  a=1
  u=T|1<<x
  if not y and C[z]>>w&1:v.append(s|w<<5|1<<10|u<<11)
  else:j(s,w,y,f,l,o&~(1<<x),t&~(1<<x),u,v,z)
 if not a and T:v.append(s|q<<5|T<<11)
def g(b,w,k,z):
 u=b if z==0 else w
 t=w if z==0 else b
 o=b|w
 v=[]
 m=u
 while m:
  L=m&-m
  q=L.bit_length()-1
  m^=L
  y=(k>>q)&1
  f=0 if y else(0 if z==0 else 2)
  d=3 if y else(1 if z==0 else 3)
  j(q,q,y,f,d,o^1<<q,t,0,v,z)
 if v:return v,1
 m=u
 while m:
  L=m&-m
  q=L.bit_length()-1
  m^=L
  y=(k>>q)&1
  f=0 if y else(0 if z==0 else 2)
  d=3 if y else(1 if z==0 else 3)
  for e in range(f,d+1):
   w=S[q*4+e]
   if w>=0 and not(o>>w)&1:v.append(q|w<<5|(1<<10 if not y and C[z]>>w&1 else 0))
 return v,0
def a(b,w,k,z,v):
 f=v&31
 t=v>>5&31
 c=v>>11
 if z==0:b^=1<<f|1<<t;w&=~c
 else:w^=1<<f|1<<t;b&=~c
 k&=~c
 if k>>f&1:k^=1<<f|1<<t
 elif v>>10&1:k|=1<<t
 return b,w,k
def e(b,w,k,z):
 m=p=0
 v=b
 while v:
  L=v&-v
  q=L.bit_length()-1
  v^=L
  if k>>q&1:m+=K;p+=G[q]
  else:m+=100;p+=N[q]
 v=w
 while v:
  L=v&-v
  q=L.bit_length()-1
  v^=L
  if k>>q&1:m-=K;p-=G[31-q]
  else:m-=100;p-=N[31-q]
 s=m+p+int(m*(24-(b|w).bit_count())/96)
 return s if z==0 else-s
T={}
I=[0]*256
H=[0]*2048
O=0
L=0
X=0
def Y(r,p):return r+p if r>M-128 else r-p if r<-M+128 else r
def o(v,t,c,p,z,k):
 def y(m):
  w=m&1023
  if w==t and m>>11==c:return 1<<30
  q=m>>11
  if q:return(1<<29)+(q.bit_count()*4+(q&k).bit_count())*2+(m>>10&1)
  if m>>10&1:return 1<<28
  if w==I[p*2]:return(1<<27)+1
  if w==I[p*2+1]:return 1<<27
  return H[z*1024+w]
 v.sort(key=y,reverse=1)
def s(b,w,k,z,Q,p,d,A,Y2,y):
 global O,X
 O+=1
 if L and O>=L:X=1;return 0
 if Q>=40:return 0
 v,c=g(b,w,k,z)
 if not v:return-M+p
 if y+p>=400:return 0
 if d<=0 and not c:return e(b,w,k,z)
 t=b|w<<32|k<<64|z<<96|Q<<97
 n=T.get(t)
 u=None
 q=0
 if n:
  u,q=n[3],n[4]
  if n[0]>=d:
   r=Y(n[1],-p)
   f=n[2]
   if f==1:return r
   if f==2 and r>=Y2:return r
   if f==3 and r<=A:return r
 o(v,u,q,p,z,k)
 A0=A
 W=-M-1
 V=v[0]
 for m in v:
  r=-s(*a(b,w,k,z,m),z^1,0 if m>>11 else Q+1,p+1,d-1,-Y2,-A,y)
  if X:return 0
  if r>W:W=r;V=m
  if r>A:A=r
  if A>=Y2:
   if not(m>>11) and not(m>>10&1):
    Pk=m&1023
    if I[p*2]!=Pk:I[p*2+1]=I[p*2];I[p*2]=Pk
    H[z*1024+Pk]+=d*d+1
   break
 T[t]=(d,3 if W<=A0 else 2 if W>=Y2 else 1,Y(W,p),V&1023,V>>11)
 return W
def t(v,L):
 f=v&31
 q=v>>5&31
 c=v>>11
 for m in L:
  p=[(ord(m[i])-97,ord(m[i+1])-49) for i in range(0,len(m),2)]
  if p[0][1]*4+(p[0][0]>>1)!=f or p[-1][1]*4+(p[-1][0]>>1)!=q:continue
  k=0
  for (a,b),(d,e) in zip(p,p[1:]):
   if abs(b-e)==2:k|=1<<((b+e)//2*4+((a+d)//2>>1))
  if k==c:return m
 return L[0]
def c(b,w,k,z,Q,y):
 global O,L,X
 v,_=g(b,w,k,z)
 if len(v)==1:return v[0]
 R=v
 W=v[0]
 O=0
 for d in range(1,65):
  L=0 if d==1 else 8000
  X=0
  A=-M-1
  D=[]
  for m in R:
   r=-s(*a(b,w,k,z,m),z^1,0 if m>>11 else Q+1,1,d-1,-M-1,-A,y)
   if X:break
   D.append((r,m))
   if r>A:A=r
  if X:break
  D.sort(key=lambda t:-t[0])
  R=[m for _,m in D]
  W=R[0]
  if D[0][0]>=M-128:break
 return W
def p(x,b):
 try:
  with U.urlopen(U.Request(E+x,data=J.dumps(b).encode()))as r:return J.load(r)
 except Exception:raise SystemExit(1)
def u(t):
 q,s,Q=t.split()
 b=w=k=0
 for i,ch in enumerate(q):
  j="bBwW".find(ch)
  if j<0:continue
  if j<2:b|=1<<i
  else:w|=1<<i
  if j&1:k|=1<<i
 return b,w,k,0 if s=='b' else 1,int(Q)
while 1:
 Z=p("/game",{})
 if Z["status"]=="done":break
 while Z["status"]=="your_move":
  b,w,k,z,Q=u(Z["position"])
  Z=p("/move",{"game":Z["game"],"move":t(c(b,w,k,z,Q,Z["plies"]),Z["legal_moves"])})
