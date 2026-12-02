import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=U.Request(E+p,json.dumps(b).encode(),{"Content-Type":"application/json"})
 return json.load(U.urlopen(r))
SQ=[];R=range(32)
for i in R:
 r=i//4;SQ.append(((i%4)*2+r%2,r))
ST=[[-1]*4 for _ in R];JM=[[0]*4 for _ in R]
for i,(f,r) in enumerate(SQ):
 for d,(a,b) in enumerate([(-1,1),(1,1),(-1,-1),(1,-1)]):
  x,y=f+a,r+b
  if 0<=x<8 and 0<=y<8:ST[i][d]=y*4+x//2
for i in R:
 for d in range(4):
  t=ST[i][d];JM[i][d]=(t,ST[t][d]) if t>=0 and ST[t][d]>=0 else 0
BV,WV,KV,FB,FW=[[0]*32 for _ in range(5)]
for i,(f,r) in enumerate(SQ):
 c=3 if 2<=f<=5 else 0;BV[i]=100+[0,2,5,9,14,22,34,0][r]+c+(8 if r==0 else 0)
 KV[i]=295+(3-abs(2*f-7)//2)*3+(3-abs(2*r-7)//2)*2
 for d in range(4):
  if ST[i][d]>=0:(FB if d<2 else FW)[i]|=1<<ST[i][d]
for i in R:WV[i]=BV[31-i]
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def caps(bm,bk,wm,wk,s):
 o=bm|bk|wm|wk;mi,ki,fo=(wm,wk,bm|bk) if s else (bm,bk,wm|wk);out=[]
 for q in bits(mi|ki):jp(q,(0,1,2,3) if ki>>q&1 else (2*s,2*s+1),o,fo,(q,),0,out,s,ki)
 return out
def jp(q,ds,o,fo,pa,cm,out,s,ki):
 ex=0
 for d in ds:
  j=JM[q][d]
  if not j:continue
  m,l=j
  if fo>>m&1 and not o>>l&1:
   ex=1;np=pa+(l,);nc=cm|(1<<m);r=SQ[l][1]
   if not ki>>pa[0]&1 and r==(0 if s else 7):out.append((np,nc))
   else:jp(l,ds,o^(1<<q)^(1<<m)|(1<<l),fo^(1<<m),np,nc,out,s,ki)
 if not ex and len(pa)>1:out.append((pa,cm))
def quiet(bm,bk,wm,wk,s):
 o=bm|bk|wm|wk;mi,ki,fo=(wm,wk,bm|bk) if s else (bm,bk,wm|wk);out=[]
 for q in bits(mi|ki):
  for d in ((0,1,2,3) if ki>>q&1 else (2*s,2*s+1)):
   t=ST[q][d]
   if t>=0 and not o>>t&1:out.append(((q,t),0))
 return out
def apply(bm,bk,wm,wk,s,mv):
 pa,cm=mv;a,b=pa[0],pa[-1];L=[bm,bk,wm,wk];mi=2*s;ki=mi+1
 if L[ki]>>a&1:L[ki]=L[ki]^(1<<a)|(1<<b)
 elif SQ[b][1]==(0 if s else 7):L[mi]^=1<<a;L[ki]|=1<<b
 else:L[mi]=L[mi]^(1<<a)|(1<<b)
 L[2-2*s]&=~cm;L[3-2*s]&=~cm
 return tuple(L)
def ev(bm,bk,wm,wk):
 o=bm|bk|wm|wk;e=~o;t=0
 for q in bits(bm):t+=BV[q]+BC(FB[q]&e)*3
 for q in bits(bk):t+=KV[q]+BC((FB[q]|FW[q])&e)*3
 for q in bits(wm):t-=WV[q]+BC(FW[q]&e)*3
 for q in bits(wk):t-=KV[q]+BC((FB[q]|FW[q])&e)*3
 t+=((BC(bm)-BC(wm))*100+(BC(bk)-BC(wk))*295)*(24-BC(o))//60
 return t
TT={};ND=[0];RT=[0];I=10**9;BC=int.bit_count
def nm(bm,bk,wm,wk,s,dep,al,be,pl,nc):
 ND[0]+=1
 if ND[0]>0:1/0
 if nc>=40:
  mt=((BC(bm)-BC(wm))*100+(BC(bk)-BC(wk))*295)*(1-2*RT[0])
  dv=-max(-25,min(25,mt//6));return dv if s==RT[0] else -dv
 cp=caps(bm,bk,wm,wk,s)
 if cp:ms=cp
 else:
  if dep<=0:
   e=ev(bm,bk,wm,wk);return e if s==0 else -e
  ms=quiet(bm,bk,wm,wk,s)
  if not ms:return pl-100000
 k=bm|bk<<32|wm<<64|wk<<96|s<<128;e=TT.get(k)
 if e and e[0]>=dep and (e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=al):return e[2]
 if cp:ms.sort(key=lambda m:-BC(m[1]))
 else:
  V=WV if s else BV;ms.sort(key=lambda m:-(V[m[0][1]]-V[m[0][0]]))
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 a0=al;bs=-I;bmv=ms[0]
 for mv in ms:
  n=apply(bm,bk,wm,wk,s,mv);nd=dep if cp else dep-1;nn=0 if mv[1] else nc+1
  v=-nm(n[0],n[1],n[2],n[3],s^1,nd,-be,-al,pl+1,nn)
  if v>bs:bs,bmv=v,mv
  if bs>al:al=bs
  if al>=be:break
 TT[k]=(dep,0 if a0<bs<be else (1 if bs>=be else 2),bs,bmv)
 return bs
def choose(bm,bk,wm,wk,s,nc):
 cp=caps(bm,bk,wm,wk,s);ms=cp if cp else quiet(bm,bk,wm,wk,s)
 if len(ms)<2:return ms[0] if ms else None
 TT.clear();RT[0]=s;ND[0]=-min(42000,19000+(24-BC(bm|bk|wm|wk))*1300)
 k=bm|bk<<32|wm<<64|wk<<96|s<<128;best=ms[0];dep=1
 while dep<41:
  try:nm(bm,bk,wm,wk,s,dep,-I,I,0,nc)
  except ZeroDivisionError:break
  best=TT[k][3];dep+=1
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();v=[0,0,0,0]
  for i,ch in enumerate(ps[0]):
   if ch!=".":v["bBwW".index(ch)]|=1<<i
  bm,bk,wm,wk=v
  mv=choose(bm,bk,wm,wk,ps[1]!="b",int(ps[2]))
  mv="".join(chr(97+SQ[q][0])+str(SQ[q][1]+1) for q in mv[0]) if mv else ""
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
