"""Check OEIS A243164(ii) for 7 <= n and p_n < 20,000,000.
Uses a smallest-prime-factor sieve on t = (p-1)//2 to list factors for p-1.
"""
from array import array
from math import isqrt
if not __debug__: raise RuntimeError("Run without -O")
B = 20_000_000
flag = bytearray(b'\1')*B
flag[0:2] = bytes(2)
for i in range(2,isqrt(B)+1):
    if flag[i]:
        flag[i*i::i]=bytes(1+(B-1-i*i)//i)
spf = array('H',[0])*(B//2)
for q in range(isqrt(B//2),1,-1):
    if flag[q]:
        spf[q*q::q] = array('H',[q])*(1+(B//2-1-q*q)//q)
def orders(p):
    t=(p-1)//2
    yield t
    while t>1:
        d=spf[t] or t
        if d>2:yield (p-1)//d
        while t%d==0:t//=d
def witness(p,n):
    tests=list(orders(p))
    for k in range(n//2,0,-1):
        m=(k*(n-k))%p
        if all(pow(m,e,p)!=1 for e in tests):
            assert 0<k<n and 0<m<p and pow(m,p-1,p)==1
            return k
    raise ValueError((p,n))
n=0
best=-1
for p in range(2,B):
    if not flag[p]:continue
    n+=1
    if n<=6:continue
    k=witness(p,n)
    if best<n//2-k:
        best=n//2-k
        where=n
    last=p
print(f'PASS. p < {B}, last p={last}, last n={n}, checked {n-6} indices.')
print(f'Largest offset from floor(n/2) is {best} at n={where}.')
