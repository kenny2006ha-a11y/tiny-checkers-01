import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=(r+dr,f+df)
  if 0<=a[0]<8 and 0<=a[1]<8:
   j=a[0]*4+(a[1]-a[0]%2)//2
   l=(r+2*dr,f+2*df)
   k=l[0]*4+(l[1]-l[0]%2)//2 if 0<=l[0]<8 and 0<=l[1]<8 else -1
   d.append((j,k))
  else:d.append((-1,-1))
 N.append(d)
def nm(i):
 r,f=i//4,(i%4)*2+i//4%2
 return F[f]+str(r+1)
def ds(p,s):
 return range(4) if abs(p)==2 else ((0,1) if s>0 else (2,3))
def jg(b,s,i,p,pa,ca,out):
 f=0
 for d in ds(p,s):
  a,l=N[i][d]
  if a>=0 and l>=0 and b[a]*s<0 and not b[l]:
   f=1
   c=b[:];c[i]=0;c[a]=0
   if abs(p)==1 and (l//4==7 if s>0 else l//4==0):
    c[l]=p*2;out.append((pa+(l,),ca+(a,)))
   else:
    c[l]=p;jg(c,s,l,p,pa+(l,),ca+(a,),out)
 if not f and len(pa)>1:out.append((pa,ca))
def caps(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:jg(b,s,i,p,(i,),(),o)
 return o
def gen(b,s):
 c=caps(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p,s):
    a,_=N[i][d]
    if a>=0 and not b[a]:o.append(((i,a),()))
 return o
def ap(b,m):
 b=b[:];p=b[m[0][0]];b[m[0][0]]=0
 for c in m[1]:b[c]=0
 e=m[0][-1]
 if abs(p)==1 and (e//4==7 if p>0 else e//4==0):p*=2
 b[e]=p
 return b
def ev(b,s):
 t=0;q=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;f=(i%4)*2+r%2
  if abs(p)==1:
   v=100+8*(r if p>0 else 7-r)+(4 if 2<=f<=5 else 0)
   if (p>0 and r==0) or (p<0 and r==7):v+=10
  else:
   v=300+6*(min(f,7-f)+min(r,7-r))
  q+=(100 if abs(p)==1 else 300)*(1 if p*s>0 else -1)
  t+=v if p*s>0 else -v
 return t+q*(24-n)//40
TT={}
ND=0
LIM=14000
KI={}
class C(Exception):pass
def ok(b,m):
 c=len(m[1])
 if c:
  v=sum(100 if abs(b[x])==1 else 300 for x in m[1])
  return (c*1000+v,1 if (m[0][-1]//4==7 or m[0][-1]//4==0) else 0)
 e=m[0][-1];s0=m[0][0]
 return (1 if (e//4==7 or e//4==0) else 0,KI.get((s0,e),0))
def qs(b,s,a,be):
 m=gen(b,s)
 if not m:return -9999
 if not m[0][1]:return ev(b,s)+3*len(m)
 for mv in sorted(m,key=lambda x:ok(b,x),reverse=True):
  v=-qs(ap(b,mv),-s,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def ns(b,s,d,a,be,pl):
 global ND
 ND+=1
 if ND>LIM:raise C
 if d<=0:return qs(b,s,a,be)
 k=(tuple(b),s,d)
 e=TT.get(k);tb=None
 if e:
  v,fl,tb=e
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=a:return v
 m=gen(b,s)
 if not m:return -9999+pl
 ao=a;best=-99999;bm=None
 ms=sorted(m,key=lambda x:ok(b,x),reverse=True)
 if tb in ms:ms.remove(tb);ms.insert(0,tb)
 for mv in ms:
  v=-ns(ap(b,mv),-s,d-1,-be,-a,pl+1)
  if v>=be:
   TT[k]=(v,1,mv);KI[(mv[0][0],mv[0][-1])]=KI.get((mv[0][0],mv[0][-1]),0)+1;return v
  if v>best:best=v;bm=mv
  if v>a:a=v
 TT[k]=(best,0 if best>ao else 2,bm)
 return best
def choose(b,s):
 global ND
 m=gen(b,s)
 if len(m)==1:return m[0]
 best=m[0];ND=0
 for d in range(1,30):
  db=None;dv=-99999
  try:
   for mv in sorted(m,key=lambda x:ok(b,x),reverse=True):
    v=-ns(ap(b,mv),-s,d-1,-99999,99999,1)
    if v>dv:dv=v;db=mv
  except C:
   break
  if db:best=db
 return best
def post(p,body):
 r=u.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:
  return {"status":"error","error":str(e)}
def parse(p):
 s=p.split()[0]
 return [{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c] for c in s]
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 TT.clear()
 while g.get("status")=="your_move":
  b=parse(g["position"])
  s=1 if g["position"].split()[1]=="b" else -1
  mv="".join(nm(i) for i in choose(b,s)[0])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
