# OEIS A243164 · Two primitive root conjectures

[中文说明](README-zh.md)

The [proof of part (ii)](A243164-ii-proof.md) concerns positive summands with unrestricted primality. The [OEIS source](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A243/A243164.seq) gives the two different conjectures in its comment lines.

The [proof of part (i)](A243164-i-companion.md) gives a direct derivation for the first conjecture using an external Dirichlet GRH input. The proof of the second conjecture is independent of that input.

## Reproduction

Run from this directory. For part (i) the C# and prime_multiplier.py runs each cover the full finite range. For part (ii) the first calculation suffices and the C# run independently checks a longer interval.

Python 3.10 or later, standard library only, with ordinary assertions enabled

```shell
python independent.py
```

Expected [Python output](independent.log) has 1,270,601 checked indices, ending at prime 19,999,999. The code sieves all prime moduli, factors half the group order and searches from the middle outwards.

PowerShell 7, in a fresh process

```powershell
Add-Type -Path ./Check243164.cs -CompilerOptions '/optimize+'
[Check243164]::Run()
```

Expected [C# output](Check243164.log) has 5,761,449 checked indices, ending at prime 99,999,989. The elapsed time depends on the machine. The code uses an odd-number sieve for both the prime moduli and the factorization of the full group order, and searches from the smallest positive summand upwards. It also reports finite data for the separate first conjecture, which is the [Left to Solve target](https://lefttosolve.com/p/oeis-a243164/agent.txt).

A third script checks the full finite range of the companion note for part (i). It searches primes downwards below each index and uses a separate divisor sieve.

~~~shell
python prime_multiplier.py
~~~

The [recorded output](prime_multiplier.log) covers the same 5,761,449 indices as the C# implementation. The greatest gap between the index and its largest successful prime is 810.

All implementations exit with an error if the required witness is absent. No tables or network access are needed. This folder is a research draft for independent review.
