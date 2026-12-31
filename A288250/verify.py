from frames import walk, slope, clash, det
import itertools
def decode(s):
 _,n,a,*rest=s.split(); n,a=int(n),int(a)
 P=[divmod(int(t),32) for t in rest]
 assert len(P)==n and set(x for x,y in P)==set(range(n)) and set(y for x,y in P)==set(range(n))
 edges=list(walk(P))
 assert len({slope(x,y) for x,y in edges})==n
 assert all(not clash(*f,*g) for f,g in itertools.combinations(edges,2))
 assert abs(sum(det(u,v)for u,v in edges))==a
 def normalize(x):
  i=x.index(min(x))
  return tuple(x[i:]+x[:i])
 v=set()
 for flip,sx,sy in itertools.product([0,1],repeat=3):
  t=[(x if sx else n-1-x,y if sy else n-1-y)for x,y in P]
  if flip:t=[(y,x)for x,y in t]
  v.add(min(normalize(t),normalize(t[::-1])))
 return a,min(v),len(v)
