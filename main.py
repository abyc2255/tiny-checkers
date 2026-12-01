import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL')
if not U:raise SystemExit
D=((1,-1),(1,1),(-1,-1),(-1,1))
N=[];NM=[]
for i in range(32):
 r=i//4;c=(i%4)*2+r%2;NM.append(chr(97+c)+str(r+1));t=[]
 for dr,dc in D:
  a=r+dr;b=c+dc
  j=a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1
  a+=dr;b+=dc
  k=a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1
  t.append((j,k))
 N.append(t)
def jp(b,s,o,p,sd,pa,ca,out):
 d=(0,1) if p==1 else (2,3) if p==-1 else (0,1,2,3)
 f=0
 for z in d:
  j,k=N[s][z]
  if k<0 or b[k] or not b[j] or b[j]*sd>0:continue
  f=1;q=b[j];b[j]=0;b[s]=0;b[k]=p
  if(p==1 and k//4==7)or(p==-1 and k//4==0):out.append((o,pa+(k,),ca+(j,)))
  else:jp(b,k,o,p,sd,pa+(k,),ca+(j,),out)
  b[k]=0;b[j]=q;b[s]=p
 if not f and ca:out.append((o,pa,ca))
def gn(b,sd):
 o=[]
 for i,p in enumerate(b):
  if p*sd>0:jp(b,i,i,p,sd,(),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*sd>0:
   for z in ((0,1) if p==1 else (2,3) if p==-1 else (0,1,2,3)):
    j=N[i][z][0]
    if j>=0 and not b[j]:o.append((i,(j,),()))
 return o
def ap(b,s,pa,ca):
 c=b[:];p=c[s];c[s]=0
 for j in ca:c[j]=0
 e=pa[-1]
 if p==1 and e//4==7:p=2
 if p==-1 and e//4==0:p=-2
 c[e]=p
 return c
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+5*(i//4)
  elif p==2:s+=165
  elif p==-1:s-=135-5*(i//4)
  elif p==-2:s-=165
 return s
def ky(b,m):
 v=0
 for j in m[2]:v+=3 if abs(b[j])==2 else 1
 e=m[1][-1]
 if(b[m[0]]==1 and e//4==7)or(b[m[0]]==-1 and e//4==0):v+=2
 return -v
class X(Exception):pass
TT={};C=[0]
def ab(b,sd,d,a,be):
 C[0]+=1
 if C[0]>20000:raise X
 k=(tuple(b),sd);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(b,sd)
 if not ms:return -10000
 if d<=0:
  if ms[0][2]:return qs(b,sd,a,be)
  return sd*ev(b)
 ms.sort(key=lambda m:ky(b,m))
 if e:
  try:ms.remove(e[3]);ms.insert(0,e[3])
  except ValueError:pass
 oa=a;bt=-10000;bm=ms[0]
 for m in ms:
  v=-ab(ap(b,m[0],m[1],m[2]),-sd,d-1,-be,-a)
  if v>bt:bt=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,bt,1 if a>=be else 0 if bt>oa else 2,bm)
 return bt
def qs(b,sd,a,be):
 C[0]+=1
 if C[0]>20000:raise X
 ms=gn(b,sd)
 if not ms:return -10000
 if not ms[0][2]:return sd*ev(b)
 ms.sort(key=lambda m:ky(b,m))
 for m in ms:
  v=-qs(ap(b,m[0],m[1],m[2]),-sd,-be,-a)
  if v>a:a=v
  if a>=be:return a
 return a
def rs(b,sd,D,ms):
 a=-10**9;bv=-10000;bm=ms[0]
 for m in sorted(ms,key=lambda m:ky(b,m)):
  v=-ab(ap(b,m[0],m[1],m[2]),-sd,D-1,-10**9,-a)
  if v>bv:bv=v;bm=m
  if v>a:a=v
 return bv,bm
def rt(b,sd,ms):
 C[0]=0;ms.sort(key=lambda m:ky(b,m));bm=ms[0]
 for D in (2,4,6,8,10,12):
  try:v,m=rs(b,sd,D,ms)
  except X:break
  bm=m
 return bm
def rq(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as f:return json.load(f)
P={'.':0,'b':1,'B':2,'w':-1,'W':-2}
s=rq('/game',{})
while 1:
 if s.get('status')=='done':break
 if s.get('status')!='your_move':
  s=rq('/game',{});continue
 ps=s['position'].split();b=[P[c] for c in ps[0]];sd=1 if ps[1]=='b' else -1
 lg=s.get('legal_moves') or []
 try:
  ms=gn(b,sd)
  mv=ms[0] if len(ms)==1 else rt(b,sd,ms)
  mv=''.join(NM[x] for x in (mv[0],)+mv[1])
  if mv not in lg:mv=lg[0]
 except Exception:mv=lg[0] if lg else ''
 if not mv:break
 s=rq('/move',{'game':s['game'],'move':mv})
