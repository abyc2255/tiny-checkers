import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
B=20000
H=100000
V=10**9
X=16
D={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
N=0
T={}
S=[];J=[];A=(0,0,2,4,7,11,16,0);P=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S+=[x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1]
  x,y=r+2*a,f+2*b;J+=[x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1]
 P[i]=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 K[i]=3*(min(f,7-f)+min(r,7-r))-6
def Q(a,b):
 q=Request(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except HTTPError as e:sys.exit(e.code)
def n(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def w(m):return "".join(n(i)for i in m[0])
def r(p):
 d={".":0,"b":1,"B":2,"w":3,"W":4}
 return[d[c]for c in p.split()[0]]
def j(b,i,v,a,c,o):
 f=0
 for d in D[v]:
  k=J[i*4+d]
  if k<0 or b[k]:continue
  m=S[i*4+d]
  if b[m] and(b[m]<3)!=(v<3):
   f=1;e=b[m];b[m]=0;b[i]=0;b[k]=v;a+=[k];c+=[(m,e)]
   if(v==1 and k>=28)or(v==3 and k<4):o+=[(tuple(a),tuple(c))]
   else:j(b,k,v,a,c,o)
   a.pop();c.pop();b[m]=e;b[i]=v;b[k]=0
 if not f and len(a)>1:o+=[(tuple(a),tuple(c))]
def g(b,d):
 c=[]
 for i in range(32):
  v=b[i]
  if v and(v<3)==(d>0):j(b,i,v,[i],[],c)
 if c:return c
 q=[]
 for i in range(32):
  v=b[i]
  if v and(v<3)==(d>0):
   for x in D[v]:
    k=S[i*4+x]
    if k>=0 and not b[k]:q+=[((i,k),())]
 return q
def m(b,z):
 a,c=z;v=b[a[0]];b[a[0]]=0
 for x,_ in c:b[x]=0
 l=a[-1];t=v
 if v==1 and l>=28:t=2
 elif v==3 and l<4:t=4
 b[l]=t
 return v
def u(b,z,v):
 a,c=z;b[a[-1]]=0
 for x,e in c:b[x]=e
 b[a[0]]=v
def e(b,d):
 s=t=0;z=0
 for i in range(32):
  v=b[i]
  if v:
   z+=1
   if v==1:s+=100;t+=P[i]
   elif v==3:s-=100;t-=P[31-i]
   elif v==2:s+=130;t+=K[i]
   else:s-=130;t-=K[31-i]
 x=s+t+int(s*(24-z)/96)
 return x if d>0 else -x
class A(Exception):pass
def q(b,d,a,y,h):
 global N
 N+=1
 if N>B:raise A
 z=g(b,d)
 if not z:return -H+h
 if z[0][1]:
  x=-V
  for w in z:
   v=m(b,w);o=-q(b,-d,-y,-a,h+1);u(b,w,v)
   if o>x:x=o
   if o>a:a=o
   if a>=y:break
  return x
 s=e(b,d)
 return s if s<y else y
def f(b,d,p,a,y,h):
 global N
 N+=1
 if N>B:raise A
 if p<=0:return q(b,d,a,y,h)
 k=(bytes(b),d);t=T.get(k);z=None
 if t and t[0]>=p:
  _,o,n,z=t
  if n==0:return o
  if n==1 and o>=y:return o
  if n==2 and o<=a:return o
 z2=g(b,d)
 if not z2:return -H+h
 if z:z2.sort(key=lambda w:0 if w==z else 1)
 z2.sort(key=lambda w:(-len(w[1]),-len(w[0])))
 x=-V;w0=z2[0];a0=a
 for w in z2:
  v=m(b,w);o=-f(b,-d,p-1,-y,-a,h+1);u(b,w,v)
  if o>x:x=o;w0=w
  if o>a:a=o
  if a>=y:break
 T[k]=(p,x,0 if x>a0 and x<y else 1 if x>=y else 2,w0)
 return x
def y(b,d,l):
 global N
 if len(l)==1:return l[0]
 z=g(b,d)
 if not z:return l[0]
 N=0;best=z[0]
 o=sorted(z,key=lambda w:(-len(w[1]),-len(w[0])))
 for p in range(1,X+1):
  try:
   cur=None;a=-V
   for t in o:
    v=m(b,t);s=-f(b,-d,p-1,-V,-a,1);u(b,t,v)
    if cur is None or s>a:a=s;cur=t
   best=cur
  except A:break
  if N>B:break
 s=w(best)
 return s if s in l else l[0]
while 1:
 g2=Q("/game",{})
 if g2["status"]=="done":break
 while g2["status"]=="your_move":
  d=1 if g2["position"].split()[1]=="b" else -1
  g2=Q("/move",{"game":g2["game"],"move":y(r(g2["position"]),d,g2["legal_moves"])})
 print("game",g2["game"],g2["outcome"],g2["reason"],file=sys.stderr)
