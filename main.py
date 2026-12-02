import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
R=[i//4 for i in range(32)]
F=[i%4*2+i//4%2 for i in range(32)]
J=[];T=[]
for i in range(32):
 j=[];t=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  r,f=R[i]+a,F[i]+b
  if 0<=r<8 and 0<=f<8:
   x=r*4+(f-r%2)//2;t.append((x,a));r+=a;f+=b
   if 0<=r<8 and 0<=f<8:j.append((r*4+(f-r%2)//2,x,a))
 J.append(j);T.append(t)
A=[0,0,2,4,7,11,16,0]
def V(i):
 r=R[i];f=F[i];return A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
VM=[V(i)for i in range(32)]
VW=[V(31-i)for i in range(32)]
VK=[3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32)]
N=[0];B=24000;TT={};K=[0]*16
class A(Exception):pass
def C(b,s,i,p,o):
 v=b[i]
 for l,m,d in J[i]:
  if v==s and d!=s:continue
  if b[m]*s<0 and b[l]==0:
   q=b[m];b[l]=v;b[i]=0;b[m]=0;n=len(o)
   if v==s and R[l]==(7 if s==1 else 0):o.append(p+[l])
   else:
    C(b,s,l,p+[l],o)
    if len(o)==n:o.append(p+[l])
   b[i]=v;b[m]=q;b[l]=0
def G(b,s):
 o=[]
 for i in range(32):
  if b[i]*s>0:C(b,s,i,[i],o)
 if o:return o,1
 for i in range(32):
  v=b[i]
  if v*s>0:
   for t,d in T[i]:
    if b[t]==0 and(v!=s or d==s):o.append([i,t])
 return o,0
def Y(b,m):
 p=b[m[0]];b[m[0]]=0;c=[]
 for a,d in zip(m,m[1:]):
  if abs(R[a]-R[d])==2:
   r=(R[a]+R[d])//2;f=(F[a]+F[d])//2;k=r*4+(f-r%2)//2
   if b[k]:c.append((k,b[k]));b[k]=0
 q=p
 if p==1 and R[m[-1]]==7:q=2
 elif p==-1 and R[m[-1]]==0:q=-2
 b[m[-1]]=q
 return p,c
def Z(b,m,p,c):
 b[m[-1]]=0
 for k,q in c:b[k]=q
 b[m[0]]=p
def E(b,s):
 t=0;u=0;n=0
 for i in range(32):
  v=b[i]
  if v==1:t+=100+VM[i];u+=100;n+=1
  elif v==-1:t-=100+VW[i];u-=100;n+=1
  elif v==2:t+=130+VK[i];u+=130;n+=1
  elif v==-2:t-=130+VK[i];u-=130;n+=1
 return (t+int(u*(24-n)/96))*s
def Q(b,s,a,e):
 N[0]+=1
 if N[0]>=B:raise A
 m,c=G(b,s)
 if not m:return -10000
 if not c:return E(b,s)
 m.sort(key=lambda v:-len(v))
 for v in m:
  p,k=Y(b,v);x=-Q(b,-s,-e,-a);Z(b,v,p,k)
  if x>=e:return e
  if x>a:a=x
 return a
def S(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>=B:raise A
 m,c=G(b,s)
 if not m:return -10000+y
 if d<=0:return Q(b,s,a,e)
 k=(tuple(b),s);t=TT.get(k)
 if t in m:m.remove(t);m.insert(0,t)
 else:m.sort(key=lambda v:(-len(v),-R[v[-1]]*s))
 h=K[y]
 if h in m:m.remove(h);m.insert(1,h)
 w=None;j=0
 for v in m:
  p,n=Y(b,v)
  x=-S(b,-s,d-1,-a-1,-a,y+1)if j else -S(b,-s,d-1,-e,-a,y+1)
  if j and a<x<e:x=-S(b,-s,d-1,-e,-a,y+1)
  Z(b,v,p,n);j=1
  if x>=e:TT[k]=v;K[y]=v;return e
  if x>a:a=x;w=v
 TT[k]=w
 return a
def M(b,s):
 m,c=G(b,s)
 if len(m)==1:return m[0]
 if len(TT)>60000:TT.clear()
 N[0]=0;w=m[0];B0=b[:]
 try:
  for d in range(1,13):
   a=-10**9;v0=w;m.sort(key=lambda v:v!=w)
   for v in m:
    N[0]+=1
    if N[0]>=B:raise A
    p,k=Y(b,v);x=-S(b,-s,d-1,-10**9,-a,1);Z(b,v,p,k)
    if x>a:a=x;v0=v
   w=v0
 except A:b[:]=B0
 return w
def P(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as r:return json.load(r)
def D(x):return "abcdefgh"[F[x]]+str(R[x]+1)
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   z=g["position"].split();b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c]for c in z[0]];s=1 if z[1]=="b" else -1
   g=P("/move",{"game":g["game"],"move":"".join(D(x)for x in M(b,s))})
  print("game",g["game"],g["outcome"],g.get("reason"),file=sys.stderr)
