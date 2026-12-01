import os,json,http.client as H
N=['abcdefgh'[i%8]+str(i//8+1)for i in range(64)]
D=(7,9,-7,-9)
V={'b':1,'B':2,'w':-1,'W':-2}
LIM=25000
T={};KL=[[0,0]for _ in range(128)];HI={}
ND=[0]
class Ex(Exception):pass
def caps(B,i,s,p):
 o=[];r=i//8;f=i%8;k=abs(B[i])==2
 for d in D:
  if not k and(d<0)==(s>0):continue
  g=1 if d in(9,-7)else-1
  if not 0<=f+2*g<8:continue
  m=i+d;l=i+2*d
  if not 0<=l<64 or B[m]*s>=0 or B[l]:continue
  q=B[i];B[i]=0;B[l]=q;v=B[m];B[m]=0
  if abs(q)==1 and((s>0 and l//8==7)or(s<0 and l//8==0)):
   B[l]=2*s;o.append(p+[l])
  else:
   z=caps(B,l,s,p+[l]);o+=z if z else[p+[l]]
  B[i]=q;B[l]=0;B[m]=v
 return o
def gen(B,s):
 C=[]
 for i,x in enumerate(B):
  if x*s>0:C+=caps(B,i,s,[i])
 if C:return C
 M=[]
 for i,x in enumerate(B):
  if x*s>0:
   r=i//8;f=i%8;k=abs(x)==2
   for d in D:
    if not k and(d<0)==(s>0):continue
    g=1 if d in(9,-7)else-1
    if 0<=f+g<8:
     t=i+d
     if 0<=t<64 and not B[t]:M.append([i,t])
 return M
def ev(B,s):
 e=0;n=0
 for i,x in enumerate(B):
  if x:
   n+=1;r=i//8;f=i%8
   v=130 if abs(x)==2 else 100+(r*4 if x>0 else(7-r)*4)
   if abs(x)==2:v+=6-abs(f-3)-abs(r-3)
   e+=v if x>0 else-v
 if n<11:e+=e//3
 return e*s
def do(B,m):
 c=[];p=B[m[0]]
 for a,b in zip(m,m[1:]):
  if abs(b-a)>10:
   q=(a+b)//2;c.append((q,B[q]));B[q]=0
 B[m[0]]=0;B[m[-1]]=p
 if abs(p)==1 and((p>0 and m[-1]//8==7)or(p<0 and m[-1]//8==0)):B[m[-1]]=2 if p>0 else-2
 c.append((m[0],p));c.append((m[-1],0))
 return c
def un(B,c):
 for i,v in reversed(c):B[i]=v
def osc(B,m,s,pl):
 v=0
 for a,b in zip(m,m[1:]):
  if abs(b-a)>10:v+=abs(B[(a+b)//2])*9
 if abs(B[m[0]])==1 and((s>0 and m[-1]//8==7)or(s<0 and m[-1]//8==0)):v+=50
 k=m[0]*64+m[-1]
 if KL[pl][0]==k:v+=400
 elif KL[pl][1]==k:v+=200
 return v+HI.get(k,0)
def qs(B,s,a,b,pl):
 ND[0]+=1
 if ND[0]>LIM:raise Ex
 st=ev(B,s)
 if st>=b:return st
 if st>a:a=st
 C=[]
 for i,x in enumerate(B):
  if x*s>0:C+=caps(B,i,s,[i])
 C.sort(key=lambda m:-osc(B,m,s,pl)) if len(C)>1 else C
 for m in C:
  c=do(B,m);v=-qs(B,-s,-b,-a,pl+1);un(B,c)
  if v>a:a=v
  if a>=b:return a
 return a
def sr(B,s,d,a,b,pl):
 ND[0]+=1
 if ND[0]>LIM:raise Ex
 if d<=0:return qs(B,s,a,b,pl)
 ky=(tuple(B),s,d)
 if ky in T:return T[ky][0]
 ms=gen(B,s)
 if not ms:return-99999+pl
 ms.sort(key=lambda m:-osc(B,m,s,pl)) if len(ms)>1 else ms
 be=-10**9;bm=ms[0];co=0;a0=a;ok=0
 for m in ms:
  ab=a;c=do(B,m);v=-sr(B,-s,d-1,-b,-a,pl+1);un(B,c)
  if v>be:be=v;bm=m;ok=v>ab
  if v>a:a=v
  if a>=b:
   co=1;KL[pl][1]=KL[pl][0];KL[pl][0]=m[0]*64+m[-1];HI[m[0]*64+m[-1]]=HI.get(m[0]*64+m[-1],0)+d*d;break
 if not co and be>a0 and ok:T[ky]=(be,bm)
 return be
def think(B,s):
 ms=gen(B,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;be=ms[0]
 for d in range(1,40):
  try:
   ms.sort(key=lambda m:-osc(B,m,s,0))
   a=-10**9;bb=ms[0]
   for m in ms:
    c=do(B,m);v=-sr(B,-s,d-1,-10**9,10**9,1);un(B,c)
    if v>a:a=v;bb=m
   be=bb
  except Ex:break
 return be
U=os.environ['MAKEFUN_ENV_URL']
C=H.HTTPConnection(U.split('/')[2])
def post(p,o):
 C.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
 return json.loads(C.getresponse().read())
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  z=g['position'].split();B=[0]*64
  for k,ch in enumerate(z[0]):
   if ch!='.':
    r=k//4;B[r*8+(k%4)*2+(r&1)]=V[ch]
  s=1 if z[1]=='b' else-1
  try:m=think(B,s)
  except Exception:m=gen(B,s)[0]
  g=post('/move',{'game':g['game'],'move':''.join(N[i]for i in m)})
