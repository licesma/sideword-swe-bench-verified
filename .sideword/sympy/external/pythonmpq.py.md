---
style: plain
---

## _PyHASH_MODULUS {lead}
Used for __hash__

## PythonMPQ {doc}
Rational number implementation that is intended to be compatible with
    gmpy2's mpq.

    Also slightly faster than fractions.Fraction.

    PythonMPQ should be treated as immutable although no effort is made to
    prevent mutation (since that might slow down calculations).
    

## PythonMPQ.__new__ {doc}
Construct PythonMPQ with gcd computation and checks

## PythonMPQ.__new__#if:denominator is not None/if:isinstance(numerator, int) and isinstance(denominator, int) {lead}

PythonMPQ(n, d): require n and d to be int and d != 0


## PythonMPQ.__new__#if:denominator is not None/if:isinstance(numerator, int) and isinstance(denominator, int)/assign:divisor {lead}
This is the slow part:

## PythonMPQ.__new__#if:denominator is not None/else/if:isinstance(numerator, int) {lead}

PythonMPQ(q)

Here q can be PythonMPQ, int, Decimal, float, Fraction or str


## PythonMPQ.__new__#if:denominator is not None/else/if:isinstance(numerator, (Decimal, float, str)) {lead}
Let Fraction handle Decimal/float conversion and str parsing

## PythonMPQ.__new__#raise:TypeError {lead}

Reject everything else. This is more strict than mpq which allows
things like mpq(Fraction, Fraction) or mpq(Decimal, any). The mpq
behaviour is somewhat inconsistent so we choose to accept only a
more strict subset of what mpq allows.


## PythonMPQ._new_check {doc}
Construct PythonMPQ, check divide by zero and canonicalize signs

## PythonMPQ._new {doc}
Construct PythonMPQ efficiently (no checks)

## PythonMPQ.__int__ {doc}
Convert to int (truncates towards zero)

## PythonMPQ.__float__ {doc}
Convert to float (approximately)

## PythonMPQ.__bool__ {doc}
True/False if nonzero/zero

## PythonMPQ.__eq__ {doc}
Compare equal with PythonMPQ, int, float, Decimal or Fraction

## PythonMPQ#if:sys.version_info >= (3, 8) {lead}
The hashing algorithm for Fraction changed in Python 3.8

## PythonMPQ.__hash__~1 {lead}

Hash for Python 3.8 onwards


## PythonMPQ.__hash__~1 {doc}
hash - same as mpq/Fraction

## PythonMPQ.__hash__~2 {lead}

Hash for Python < 3.7


## PythonMPQ.__hash__~2 {doc}
hash - same as mpq/Fraction

## PythonMPQ.__hash__~2#assign:dinv {lead}
This is from fractions.py in the stdlib.

## PythonMPQ.__reduce__ {doc}
Deconstruct for pickling

## PythonMPQ.__str__ {doc}
Convert to string

## PythonMPQ.__repr__ {doc}
Convert to string

## PythonMPQ._cmp {doc}
Helper for lt/le/gt/ge

## PythonMPQ.__lt__ {doc}
self < other

## PythonMPQ.__le__ {doc}
self <= other

## PythonMPQ.__gt__ {doc}
self > other

## PythonMPQ.__ge__ {doc}
self >= other

## PythonMPQ.__abs__ {doc}
abs(q)

## PythonMPQ.__pos__ {doc}
+q

## PythonMPQ.__neg__ {doc}
-q

## PythonMPQ.__add__ {doc}
q1 + q2

## PythonMPQ.__add__#if:isinstance(other, PythonMPQ)/assign:ap, aq {lead}

This is much faster than the naive method used in the stdlib
fractions module. Not sure where this method comes from
though...

Compare timings for something like:
  nums = range(1000)
  rats = [PythonMPQ(n, d) for n, d in zip(nums[:-5], nums[5:])]
  sum(rats) # <-- time this


## PythonMPQ.__radd__ {doc}
z1 + q2

## PythonMPQ.__sub__ {doc}
q1 - q2

## PythonMPQ.__rsub__ {doc}
z1 - q2

## PythonMPQ.__mul__ {doc}
q1 * q2

## PythonMPQ.__rmul__ {doc}
z1 * q2

## PythonMPQ.__pow__ {doc}
q ** z

## PythonMPQ.__truediv__ {doc}
q1 / q2

## PythonMPQ.__rtruediv__ {doc}
z / q

## <module>#assign:PythonMPQ._compatible_types {lead}

These are the types that PythonMPQ will interoperate with for operations
and comparisons such as ==, + etc. We define this down here so that we can
include PythonMPQ in the list as well.

