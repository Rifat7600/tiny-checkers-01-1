import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
BUD=3000
def nb(i,dr,df):
 r=i//4;f=2*(i%4)+(r&1);r+=dr;f+=df
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
NB=[[nb(i,dr,df) for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))] for i in range(32)]
NM=[chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in range(32)]
def ds(p):return (0,1) if p==1 else (2,3) if p==-1 else (0,1,2,3)
def jmp(b,i,p,s,pa,cap,out):
 g=0
 for d in ds(p):
  m=NB[i][d]
  if m>=0 and b[m]*s<0:
   l=NB[m][d]
   if l>=0 and b[l]==0:
    g=1;c=b[:];c[i]=0;c[m]=0;c[l]=p;r=l//4
    if p==1 and r==7 or p==-1 and r==0:
     c[l]=p*2;out.append((pa[0],tuple(pa[1:]+[l]),tuple(cap+[m])))
    else:jmp(c,l,p,s,pa+[l],cap+[m],out)
 if not g and cap:out.append((pa[0],tuple(pa[1:]),tuple(cap)))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jmp(b,i,p,s,[i],[],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p):
    j=NB[i][d]
    if j>=0 and b[j]==0:m.append((i,(j,),()))
 return m
def app(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for x in m[2]:c[x]=0
 l=m[1][-1];r=l//4
 if p==1 and r==7:p=2
 if p==-1 and r==0:p=-2
 c[l]=p;return c
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=2*(i%4)+(r&1)
   v=100+3*r if p==1 else 100+3*(7-r) if p==-1 else 136-abs(f-3)-abs(r-3)
   t+=v if p>0 else -v
 return s*t
N=[0];TT={};D=[0]
def q(b,s,a,be,y):
 ms=gen(b,s)
 if not ms:return -9999+y
 if not ms[0][2]:return ev(b,s)
 o=-99999
 for m in ms:
  N[0]+=1
  if N[0]>BUD:raise TimeoutError
  v=-q(app(b,m),-s,-be,-a,y+1)
  if v>o:o=v
 return o
def sr(b,s,d,a,be,y):
 N[0]+=1
 if N[0]>BUD:raise TimeoutError
 ms=gen(b,s)
 if not ms:return -9999+y
 if d<=0:return q(b,s,a,be,y)
 ao=a;k=(tuple(b),s,d);e=TT.get(k)
 if e:
  if e[0]==0:return e[1]
  if e[0]==1 and e[1]>=be:return e[1]
  if e[0]==2 and e[1]<=a:return e[1]
 o=-99999
 if ms[0][2]:ms.sort(key=lambda m:-sum(100 if abs(b[x])==1 else 130 for x in m[2]))
 for m in ms:
  v=-sr(app(b,m),-s,d-1,-be,-a,y+1)
  if v>o:o=v
  if v>a:a=v
  if a>=be:break
 TT[k]=(0 if ao<o<be else 1 if o>=be else 2,o)
 return o
def best(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:-sum(100 if abs(b[x])==1 else 130 for x in m[2]))
 bm=ms[0];N[0]=0
 for d in range(1,10):
  try:
   a=-99999;cm=bm
   for m in ms:
    v=-sr(app(b,m),-s,d-1,-99999,-a,1)
    if v>a:a=v;cm=m
   bm=cm;D[0]=d
  except TimeoutError:break
 return bm
def post(p,o):
 r=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(r,timeout=600))
def run():
 global BUD
 while True:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   p=g['position'].split();b=[0]*32
   for i,ch in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
   s=1 if p[1]=='b' else -1;rt=g.get('opponent_rating') or 0
   BUD=8000 if rt<700 else 20000 if rt<1100 else 40000
   m=best(b,s)
   try:g=post('/move',{'game':g['game'],'move':''.join(NM[x] for x in (m[0],)+m[1])})
   except Exception:
    lm=g.get('legal_moves')
    if lm:g=post('/move',{'game':g['game'],'move':lm[0]})
    else:raise
if __name__=='__main__':run()
