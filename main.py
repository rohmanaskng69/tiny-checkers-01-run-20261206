import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
M=100000
N=[]
B=[];J=[];C={};R=[0]*32;P=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 N.append(F[f]+str(r+1))
 b=[];j=[]
 for d,g in ((-1,1),(1,1),(-1,-1),(1,-1)):
  x,y=f+d,r+g
  if 0<=x<8 and 0<=y<8:
   q=4*y+(x//2 if y%2==0 else (x-1)//2);b.append((q,g))
   x2,y2=f+2*d,r+2*g
   if 0<=x2<8 and 0<=y2<8:
    l=4*y2+(x2//2 if y2%2==0 else (x2-1)//2);j.append((l,q,g));C[(i,l)]=q
 B.append(b);J.append(j)
 q=7-r
 R[i]=4*q+(f//2 if q%2==0 else (f-1)//2)
 P[i]=4*r+(6 if r==0 else 0)+(2 if 2<=r<=5 and 2<=f<=5 else 0)
 K[i]=(3 if 2<=r<=5 and 2<=f<=5 else 0)+(2 if 1<=r<=6 and 1<=f<=6 else 0)
def V(b):
 return sum((100+P[i],140+K[i],-100-P[R[i]],-140-K[R[i]])[p-1] for i,p in enumerate(b) if p)
def j(b,s,i,p,o):
 q=b[i];k=q==2 or q==4;f=0
 for l,c,g in J[i]:
  if not k and g!=s:continue
  x=b[c]
  if x==0 or b[l] or (s==1 and x<3) or (s==-1 and x>2):continue
  b[c]=0;b[i]=0;b[l]=q
  r=l//4
  w=not k and (r==7 if s>0 else r==0)
  if w:o.append(p+(l,));f=1
  elif j(b,s,l,p+(l,),o):f=1
  else:o.append(p+(l,));f=1
  b[c]=x;b[i]=q;b[l]=0
 return f
def g(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p and (p<=2)==(s==1):
   j(b,s,i,(i,),c)
   if not c:
    k=p==2 or p==4
    for d,r in B[i]:
     if not k and r!=s:continue
     if b[d]==0:m.append((i,d))
 return c or m
def v(b,x):
 p=b[x[0]];b[x[0]]=0;c=[]
 for a,d in zip(x,x[1:]):
  k=C.get((a,d))
  if k is not None:c.append((k,b[k]));b[k]=0
 l=x[-1];w=(p==1 and l>27) or (p==3 and l<4)
 if w:p+=1
 b[l]=p
 return c,w
def w(b,x,c,y):
 l=x[-1];p=b[l]
 if y:p-=1
 b[l]=0
 for k,q in c:b[k]=q
 b[x[0]]=p
class A(Exception):pass
D=0;G=20000;T={}
def Q(b,s,a,z,n,p):
 global D
 D+=1
 if D>G:raise A
 if n>=40:return 0
 t=s*V(b)
 if t>=z:return z
 if t>a:a=t
 L=g(b,s)
 if not L:return -M+p
 if (L[0][0],L[0][1]) not in C:return a
 for x in L:
  c,y=v(b,x)
  o=-Q(b,-s,-z,-a,0,p+1)
  w(b,x,c,y)
  a=max(a,o)
  if a>=z:break
 return a
def S(b,s,d,a,z,n,p):
 global D
 D+=1
 if D>G:raise A
 if n>=40:return 0
 k=(bytes(b),s,n);o=T.get(k);t=None
 if o and o[0]>=d:
  _,y,f,t=o
  if f==0:return y
  if f==1:a=max(a,y)
  else:z=min(z,y)
  if a>=z:return y
 L=g(b,s)
 if not L:return -M+p
 if d<=0:return Q(b,s,a,z,n,p)
 if t and t in L:L.remove(t);L.insert(0,t)
 else:L.sort(key=lambda x:(-len(x),x))
 Y=-M-1;o2=None;a0=a
 for x in L:
  c,y=v(b,x)
  o=-S(b,-s,d-1,-z,-a,0 if c else n+1,p+1)
  w(b,x,c,y)
  if o>Y:Y=o;o2=x
  if Y>a:
   a=Y
   if a>=z:break
 f=2 if Y<=a0 else (1 if Y>=z else 0)
 if len(T)>2e5:T.clear()
 T[k]=(d,Y,f,o2)
 return Y
def h(b,s,n):
 global D
 L=g(b,s)
 if not L:return (0,0)
 if len(L)==1:return L[0]
 L.sort(key=lambda x:(-len(x),x))
 r=L[0];d=0;D=0
 while d<14:
  d+=1;a=-M-1;c2=None
  try:
   for x in L:
    c,y=v(b,x)
    o=-S(b,-s,d-1,-M-1,-a,0 if c else n+1,1)
    w(b,x,c,y)
    if o>a:a=o;c2=x
   if c2:r=c2;L.remove(r);L.insert(0,r)
  except A:break
 return r
def Y(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode())
 try:
  with u.urlopen(r) as z:return json.load(z)
 except e.HTTPError as x:sys.exit(f"HTTP {x.code}")
while 1:
 g_=Y("/game",{})
 if g_["status"]=="done":break
 while g_["status"]=="your_move":
  z=g_["position"].split();b=[0]*32
  for i,x in enumerate(z[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(x,0)
  s_=1 if z[1]=="b" else -1
  x=h(b,s_,int(z[2]))
  x="".join(N[q] for q in x)
  if x not in g_["legal_moves"]:x=max(g_["legal_moves"],key=len)
  g_=Y("/move",{"game":g_["game"],"move":x})
print(f"done: {g_['wins']} won, {g_['draws']} drawn, {g_['losses']} lost",file=sys.stderr)
