import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";M={".":0,"b":1,"B":2,"w":3,"W":4}
def Q(r,f):return r*4+(f>>1) if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
NB=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);NB.append(tuple((Q(r+a,f+b),Q(r+2*a,f+2*b))for a,b in((1,-1),(1,1),(-1,-1),(-1,1))))
C=tuple(3-abs(2*((i&3)*2+(i>>2&1))-7)//2 for i in range(32))
LIM=30000;N=[0];TT={}
class A(Exception):pass
def gen(B,s):
 o=(1,2)if s==0 else(3,4);e=(3,4)if s==0 else(1,2);cp=[];qm=[]
 def J(i,p,t):
  q=B[i];mv=False
  for d in(range(4)if q%2==0 else range(2)if s==0 else range(2,4)):
   a,b=NB[i][d]
   if b>=0 and B[a] in e and B[b]==0:
    mv=True;v=B[a];B[i]=0;B[a]=0;B[b]=q;J(b,p+(b,),t+(a,));B[b]=0;B[a]=v;B[i]=q
  if not mv and len(p)>1:cp.append((p,t))
 for i,p in enumerate(B):
  if p in o:
   ds=range(4)if p%2==0 else range(2)if s==0 else range(2,4);hit=False
   for d in ds:
    a,b=NB[i][d]
    if b>=0 and B[a] in e and B[b]==0:
     if not hit:J(i,(i,),());hit=True
    elif a>=0 and B[a]==0:qm.append(((i,a),()))
 return cp if cp else qm
def do(B,m):
 p,t=m;ch=[(p[0],B[p[0]])];q=B[p[0]];B[p[0]]=0
 for c in t:ch.append((c,B[c]));B[c]=0
 e=p[-1]
 if q==1 and e>=28:q=2
 elif q==3 and e<4:q=4
 ch.append((e,B[e]));B[e]=q;return ch
def un(B,ch):
 for x,v in ch:B[x]=v
def ev(B,s):
 t=0;n=0
 for i,p in enumerate(B):
  if p==1:t+=100+6*(i>>2)+(4 if i<4 else 0);n+=1
  elif p==2:t+=150+C[i];n+=1
  elif p==3:t-=100+6*(7-(i>>2))+(4 if i>=28 else 0);n+=1
  elif p==4:t-=150+C[i];n+=1
 if n<=8:t=t*5//4
 return t if s==0 else -t
def O(ms,B):
 def k(m):
  v=0
  for c in m[1]:v+=100 if B[c] in(1,3)else 160
  e=m[0][-1];cr=(B[m[0][0]]==1 and e>=28)or(B[m[0][0]]==3 and e<4)
  return(-len(m[1]),-v,-cr)
 return sorted(ms,key=k)
def qs(B,s,a,b,nc):
 N[0]+=1
 if N[0]>LIM:raise A
 v=ev(B,s)
 if v>=b:return b
 if v>a:a=v
 for m in O([x for x in gen(B,s)if x[1]],B):
  c=do(B,m);v=-qs(B,1-s,-b,-a,0);un(B,c)
  if v>=b:return b
  if v>a:a=v
 return a
def sr(B,s,d,a,b,nc):
 N[0]+=1
 if N[0]>LIM:raise A
 if nc>=40:return 0
 k=(bytes(B),s,d,nc);z=TT.get(k)
 if z and z[0]>=d:
  if z[3]==0:return z[1]
  if z[3]==1:a=max(a,z[1])
  else:b=min(b,z[1])
  if a>=b:return z[1]
 if d==0:return qs(B,s,a,b,nc)
 ms=gen(B,s)
 if not ms:return-100000-d
 o=O(ms,B)
 if z:o=[z[2]]+[m for m in o if m!=z[2]]
 bs=-1000000;bm=o[0];a0=a;b0=b
 for m in o:
  c=do(B,m);v=-sr(B,1-s,d-1,-b,-a,0 if m[1]else nc+1);un(B,c)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,bs,bm,0 if a0<bs<b0 else 1 if bs>=b0 else 2);return bs
def ch(B,s,nc):
 ms=gen(B,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 N[0]=0;TT.clear();bs=O(ms,B)[0]
 for d in range(2,11):
  try:
   a=-1000000;cu=bs;om=[bs]+[m for m in O(ms,B)if m!=bs]
   for m in om:
    c=do(B,m);v=-sr(B,1-s,d-1,-1000000,-a,0 if m[1]else nc+1);un(B,c)
    if v>a:a=v;cu=m
   bs=cu
  except A:break
 return bs
def nm(i):return F[(i&3)*2+(i>>2&1)]+str((i>>2)+1)
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except u.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  q=g["position"].split();B=[M[c]for c in q[0]];s=0 if q[1]=="b" else 1
  m=ch(B,s,int(q[2]));t="".join(nm(i)for i in m[0])if m else g["legal_moves"][0]
  if t not in g["legal_moves"]:t=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":t})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
