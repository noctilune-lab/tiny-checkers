import http.client as H,json,os,sys
from urllib.parse import urlparse as U
BUDGET=6000
N=["abcdefgh"[i%4*2+i//4%2]+str(i//4+1)for i in range(32)]
D=[]
for i in range(32):
 r,f=i>>2,i%4*2+(i>>2)%2;L=[]
 for d in(1,-1):
  for e in(-1,1):
   a,c,g,h=r+d,f+e,r+2*d,f+2*e
   if 0<=a<8 and 0<=c<8:L+=[(d,a*4+c//2,g*4+h//2 if 0<=g<8 and 0<=h<8 else-1)]
 D+=[L]
C=[2<=i>>2<=5 and 2<=i%4*2+(i>>2)%2<=5 for i in range(32)]
A=[0,1,3,5,8,12,17,0]
def J(b,s,q,p,t,c,o):
 k=abs(p)>1;z=0
 for d,m,j in D[q]:
  if j>=0 and(k or d==s)and b[m]*s<0 and b[j]==0:
   z=1;v=b[m];b[m]=0;t2=t+(j,);c2=c+(m,)
   if not k and j>>2==(7 if s>0 else 0):o+=[(t2,c2)]
   else:J(b,s,j,p,t2,c2,o)
   b[m]=v
 if not z and c:o+=[(t,c)]
def M(b,s):
 o=[]
 for i in range(32):
  p=b[i]
  if p*s>0:b[i]=0;J(b,s,i,p,(i,),(),o);b[i]=p
 if o:return o,1
 return[((i,m),())for i in range(32)if b[i]*s>0 for d,m,j in D[i]if b[m]==0 and(abs(b[i])>1 or d==s)],0
def P(b,s,v):
 t,c=v;x=b[:];p=x[t[0]];x[t[0]]=0
 for y in c:x[y]=0
 e=t[-1]
 if p==s and e>>2==(7 if s>0 else 0):p*=2
 x[e]=p;return x
def E(b,s,n):
 v=m=u=0
 for i in range(32):
  p=b[i]
  if p:
   u+=1;r=i>>2;a=abs(p)
   if a<2:w=100+A[r if p>0 else 7-r]+3*C[i]+6*(r==(0 if p>0 else 7)and i in(1,3,28,30));m+=100*p
   else:w=170+4*C[i];m+=170*p//a
   v+=w*(p//a)
 return s*(v+m*(24-u)//96)+3*n
class O(Exception):0
T={};K=[[0,0]for _ in range(64)];Hs={};nd=[0]
def Q(m,y,tm,c):
 if m==tm:return-10**6
 if c:return-len(m[1])
 k=K[y];return-Hs.get(m[0],0)-10**4*(m in k)
def S(b,s,d,al,be,y,q):
 nd[0]+=1
 if nd[0]>BUDGET:raise O
 if q>=40:return 0
 ms,c=M(b,s)
 if not ms:return y-9000
 if g["plies"]+y>=400:return 0
 if d<=0 and not c:return E(b,s,len(ms))
 k=(tuple(b),s);e=T.get(k);tm=0
 if e:
  tm=e[3]
  if e[0]>=d and not c:
   f=e[1];x=e[2]
   if f==0 or f==1 and x>=be or f==2 and x<=al:return x
 if len(ms)>1:ms.sort(key=lambda m:Q(m,y,tm,c))
 a0=al;bs=-10**5;bm=0
 for v in ms:
  x=-S(P(b,s,v),-s,d-1,-be,-al,y+1,0 if c else q+1)
  if x>bs:
   bs,bm=x,v
   if x>al:
    al=x
    if al>=be:
     if not c:
      z=K[y]
      if z[0]!=v:z[1]=z[0];z[0]=v
      Hs[v[0]]=Hs.get(v[0],0)+d*d
     break
 T[k]=(max(d,0),1 if bs>=be else 2 if bs<=a0 else 0,bs,bm);return bs
def R(b,s,q):
 global T,Hs,K
 ms,c=M(b,s)
 if len(ms)<2:return ms[0]
 nd[0]=0;T={};Hs={};K=[[0,0]for _ in range(64)];bt=ms[0]
 for d in range(1,40):
  try:
   al=-10**5;cur=0;ms.sort(key=lambda m:m!=bt)
   for v in ms:
    x=-S(P(b,s,v),-s,d-1,-10**5,-al,1,0 if c else q+1)
    if x>al:al,cur=x,v
   bt=cur
   if abs(al)>8000:break
  except O:break
 return bt
u=U(os.environ.get("MAKEFUN_ENV_URL")or sys.exit())
n=H.HTTPConnection(u.hostname,u.port,timeout=30)
def X(a,b):
 n.request("POST",a,json.dumps(b),{"content-type":"application/json"});r=n.getresponse();d=r.read()
 return json.loads(d)if r.status<400 else sys.exit()
while 1:
 g=X("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  l=g["legal_moves"];m=l[0]
  if len(l[1:]):
   a,s,q=g["position"].split();b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c]for c in a]
   try:
    t="".join(N[i]for i in R(b,1 if s=="b"else-1,int(q))[0])
    if t in l:m=t
   except Exception:0
  g=X("/move",{"game":g["game"],"move":m})
