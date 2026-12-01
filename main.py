import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL")
def post(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as s:return json.load(s)
 except urllib.error.HTTPError as e:sys.exit(str(e.code))
SQ=[((i%4)*2+(i//4)%2,i//4) for i in range(32)]
IX={s:i for i,s in enumerate(SQ)}
def dirs(i,sgn):
 st=[];jp=[]
 f,r=SQ[i]
 for df in(1,-1):
  for dr in(1,-1):
   if sgn and dr!=sgn:continue
   if(f+df,r+dr)in IX:
    st.append(IX[f+df,r+dr])
    if(f+2*df,r+2*dr)in IX:jp.append((IX[f+df,r+dr],IX[f+2*df,r+2*dr]))
 return st,jp
STB,STW,STK,JB,JW,JK=[],[],[],[],[],[]
for i in range(32):
 a,b=dirs(i,1);STB.append(a);JB.append(b)
 a,b=dirs(i,-1);STW.append(a);JW.append(b)
 a,b=dirs(i,0);STK.append(a);JK.append(b)
def gen(b,sd,wp=0):
 cap=[];mv=[]
 def js(bb,i,p,c,path):
  any_=0
  for mm,l in(JK[i]if abs(p)==2 else JB[i]if p>0 else JW[i]):
   v=bb[mm]
   if v and v*p<0 and not bb[l]:
    any_=1;nb=bb[:];nb[mm]=0;nb[i]=0;cr=abs(p)==1 and SQ[l][1]==(7 if p>0 else 0)
    nb[l]=p*2 if cr else p
    if cr:cap.append(((L[0],l,c+(mm,),1),path+(l,)if wp else None))
    else:js(nb,l,p,c+(mm,),path+(l,)if wp else None)
  if not any_ and c:cap.append(((L[0],i,c,0),path))
 L=[0]
 for i,p in enumerate(b):
  if p*sd>0:
   L[0]=i;js(b,i,p,(),(i,))
 if cap:return cap
 for i,p in enumerate(b):
  if p*sd>0:
   for t in(STK[i]if abs(p)==2 else STB[i]if p>0 else STW[i]):
    if not b[t]:
     cr=abs(p)==1 and SQ[t][1]==(7 if p>0 else 0)
     mv.append(((i,t,(),1 if cr else 0),(i,t)if wp else None))
 return mv
def do(b,mv):
 s,e,c,cr=mv;b=b[:];p=b[s];b[s]=0
 for x in c:b[x]=0
 b[e]=p*2 if cr else p
 return b
MB=[0]*32;KB=[0]*32
for i,(f,r) in enumerate(SQ):
 MB[i]=[0,1,3,6,10,15,22,0][r]+int((6-abs(f-3.5)-abs(r-3.5))*2)+(8 if r==0 else 0)
 KB[i]=int((6-abs(f-3.5)-abs(r-3.5))*3)
MI=[(7-r)*4+f//2 for f,r in SQ]
def ev(b,sd):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+MB[i]
  elif p==2:t+=300+KB[i]
  elif p==-1:t-=100+MB[MI[i]]
  elif p==-2:t-=300+KB[MI[i]]
 if sd<0:t=-t
 n=sum(1 for p in b if p)
 if n<=12:t+=t*(12-n)//24
 return t
N=[0];BUD=12000;TT={}
class TO(Exception):pass
def neg(b,sd,d,a,be,ply):
 N[0]+=1
 if N[0]>BUD:raise TO
 mv=gen(b,sd)
 if not mv:return-100000+ply
 if d<=0 and not mv[0][0][2]:return ev(b,sd)
 k=(bytes([x+2 for x in b]),sd);ent=TT.get(k);bm=None
 if ent and ent[0]>=d:
  if ent[2]==0:return ent[1]
  if ent[2]==1:a=max(a,ent[1])
  else:be=min(be,ent[1])
  if a>=be:return ent[1]
  bm=ent[3]
 def key(mp):
  m=mp[0];s=10000 if m==bm else 0
  for x in m[2]:s+=10*abs(b[x])
  return-(s+5*m[3])
 mv.sort(key=key)
 best=-10**9;fl=2;bbm=mv[0][0]
 for m,p in mv:
  v=-neg(do(b,m),-sd,d-1 if d>0 else 0,-be,-a,ply+1)
  if v>best:best=v;bbm=m
  if v>a:a=v;fl=0 if a<be else 1
  if a>=be:break
 TT[k]=(d,best,fl,bbm)
 return best
def name(i):return"abcdefgh"[SQ[i][0]]+str(SQ[i][1]+1)
def choose(pos,legal):
 f,sd_,nc=pos.split();sd=1 if sd_=="b" else-1
 b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in f]
 cand={}
 for m,path in gen(b,sd,1):cand["".join(name(i) for i in path)]=m
 cand={s:m for s,m in cand.items() if s in legal}
 if not cand:return legal[0]
 if len(cand)==1:return next(iter(cand))
 TT.clear();best=next(iter(cand));N[0]=0
 for d in range(1,17):
  try:
   a=-10**9;bb=best
   for s,m in cand.items():
    v=-neg(do(b,m),-sd,d-1,-10**9,-a,1)
    if v>a:a=v;bb=s
   best=bb
  except TO:break
 return best
def main():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
if __name__=="__main__":main()
