"""Cross-check OEIS A243164(i) below 10^8 by searching primes q<n downwards."""
from array import array
from math import isqrt

if not __debug__:
    raise RuntimeError("Run without -O")

B = 100_000_000
# Index j represents the odd integer 2*j+1. Every composite has a recorded
# prime divisor, not necessarily the least. All stored primes are below 10^4.
divisor = array("H", [0]) * (B // 2)
for j in range(1, (isqrt(B) + 1) // 2):
    if divisor[j] == 0:
        q = 2 * j + 1
        start = q * q // 2
        divisor[start::q] = array("H", [q]) * (1 + (len(divisor)-1-start)//q)


def exponents(p):
    m = p - 1
    yield m // 2
    r = m // (m & -m)
    while r > 1:
        d = divisor[r // 2] or r
        yield m // d
        while r % d == 0:
            r //= d


def check(p, n):
    tests = tuple(exponents(p))
    q = n - 1 if n % 2 == 0 else n - 2
    while q > 1:
        if q == 2 or not divisor[q // 2]:
            value = (q * n) % p
            if all(pow(value, exponent, p) != 1 for exponent in tests):
                assert 1 < q < n and 0 < value < p
                assert pow(value, p-1, p) == 1
                return q
        q = q - 2 if q > 3 else q - 1
    raise AssertionError((n, p))


n = 1   # 2
max_distance = 0
for j in range(1, len(divisor)):
    if divisor[j]:
        continue
    n += 1
    if n >= 7:
        p = 2 * j + 1
        q = check(p, n)
        if n - q > max_distance:
            max_distance = n - q
            where = n
print(f"PASS. p < {B}, last p={p}, last n={n}, checked {n-6} indices.")
print(f"Greatest distance n-q from the largest witness is {max_distance} at n={where}.")
