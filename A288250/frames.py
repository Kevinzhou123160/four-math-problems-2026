"""Exact boundary classification for the A288250 finite question.
Based on public LTS notes by @nixhound, especially 1118802, 1119046,
1121089, 1122316 and 1215188. Code and counts checked independently.
"""
import math,itertools,sys,collections
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def area(a,b,c):return det(sub(b,a),sub(c,a))
def slope(a,b):
 x,y=sub(b,a)
 g=math.gcd(x,y)*(1 if x>0 else -1)
 return x//g,y//g
def clash(a,b,c,d):
 if {a,b}&{c,d}:return False
 return area(a,b,c)*area(a,b,d)<=0 and area(c,d,a)*area(c,d,b)<=0
def hull(x):
 def half(p):
  s=[]
  for v in p:
   while len(s)>=2 and area(s[-2],s[-1],v)<=0:s.pop()
   s.append(v)
  return s[:-1]
 v=sorted(x)
 return half(v)+half(v[::-1])
def walk(t):return zip(t,t[1:]+t[:1])
def frame(n):
 s=n-1
 goal=2*n*n-9*n+(8 if n==22 else 9)
 allowance=2*n*n-9*n+14-goal
 h=allowance//2
 def rot(t,p):
  x,y=p
  for _ in range(t):x,y=s-y,x
  return x,y
 def mir(f,p):
  x,y=p
  return (s-x,y) if f else p
 def transform(f,t,p):return rot(t,mir(f,p))
 def canonical(E):
  return min(tuple(sorted((transform(f,t,a),transform(f,t,b)) if not f else (transform(f,t,b),transform(f,t,a)) for a,b in E)) for f in range(2) for t in range(4))
 choices=[[]for _ in range(4)]
 for t in range(4):
  for q,w,f in itertools.product(range(s-2*(h+1),s+1),range(h+2),range(2)):
   a=transform(f,t,(w,1)); b=transform(f,t,(q,0))
   if f:a,b=b,a
   miss={transform(f,t,(x,1)) for x in range(1,s) if x<w or 2*x>q+s}
   corners={p for p in [a,b] if p[0] in (0,s) and p[1] in (0,s)}
   if len(miss)+len(corners)<=h:choices[t].append((a,b,miss|corners))
 systems={}; raw=0
 def dfs(E,V,X,Y,D,miss):
  nonlocal raw
  if len(E)==4:
   raw+=1
   systems[canonical(E)]=(E,V,X,Y,D,miss)
   return
  for a,b,ban in choices[len(E)]:
   if len(miss|ban)>h:continue
   if (a not in V and (a[0] in X or a[1] in Y)) or (b not in V and (b[0] in X or b[1] in Y)):continue
   l=slope(a,b)
   if l in D or any(clash(a,b,u,v)for u,v in E):continue
   dfs(E+[(a,b)],V|{a,b},X|{a[0],b[0]},Y|{a[1],b[1]},D|{l},miss|ban)
 dfs([],set(),set(),set(),set(),set())
 cnt=collections.Counter()
 roots=[]
 for E,V,X,Y,D,miss in systems.values():
  xx=set(range(n))-X; yy=set(range(n))-Y
  F=set(itertools.product(xx,yy))
  H=hull(V|set(itertools.product([min(xx),max(xx)],[min(yy),max(yy)])))
  cost=len(miss)*2
  for p in itertools.product(range(1,s),repeat=2):
   if p in miss or p in V or p in F:continue
   side=min(area(u,v,p)for u,v in walk(H))
   if side<0:cost+=2
   if side==0:cost+=1
   if cost>allowance:break
  if cost>allowance:continue
  cnt['hull']+=1
  gaps=[(v,w) for ((u,v),(w,z)) in walk(E) if v!=w]
  assert len(E)+len(gaps)==len(V)
  assert all(area(u,v,p)>0 for u,v in gaps for p in F), (E,gaps)
  a0=sum(det(u,v) for u,v in E+gaps)
  budget=a0-len(xx)-goal
  if budget<0:continue
  cnt['budget']+=1
  def branch(idx,slopes,xs,ys,left,tri,lines):
   if idx==len(gaps):
    if tri:
     cnt['root']+=1
     roots.append((n,goal,left,E+lines,tri))
    return
   u,v=gaps[idx]
   d=slope(u,v)
   if d not in slopes:
    branch(idx+1,slopes|{d},xs,ys,left,tri,lines+[(u,v)])
   for p in sorted(F):
    x,y=p
    if x in xs or y in ys:continue
    t=area(u,v,p)
    if t<=left+1:branch(idx+1,slopes,xs|{x},ys|{y},left+1-t,tri+[(u,v,p)],lines)
  branch(0,D,X,Y,budget,[],[])
 print(n,raw,len(systems),cnt,flush=True)
 return roots
if __name__=='__main__':
 for arg in sys.argv[1:]:
  n=int(arg)
  roots=frame(n)
  with open(f'roots{n}.txt','w') as f:
   for n,goal,b,edges,tris in roots:
    print(n,goal,b,len(edges),len(tris),*(i for line in edges+tris for p in line for i in p),file=f)
