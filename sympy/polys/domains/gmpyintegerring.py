

from sympy.polys.domains.groundtypes import (
    GMPYInteger, SymPyInteger,
    factorial as gmpy_factorial,
    gmpy_gcdex, gmpy_gcd, gmpy_lcm, sqrt as gmpy_sqrt,
)
from sympy.polys.domains.integerring import IntegerRing
from sympy.polys.polyerrors import CoercionFailed
from sympy.utilities import public

@public
class GMPYIntegerRing(IntegerRing):

    dtype = GMPYInteger
    zero = dtype(0)
    one = dtype(1)
    tp = type(one)
    alias = 'ZZ_gmpy'

    def __init__(self):
        pass

    def to_sympy(self, a):
        return SymPyInteger(int(a))

    def from_sympy(self, a):
        if a.is_Integer:
            return GMPYInteger(a.p)
        elif a.is_Float and int(a) == a:
            return GMPYInteger(int(a))
        else:
            raise CoercionFailed("expected an integer, got %s" % a)

    def from_FF_python(K1, a, K0):
        return GMPYInteger(a.to_int())

    def from_ZZ_python(K1, a, K0):
        return GMPYInteger(a)

    def from_QQ(K1, a, K0):
        if a.denominator == 1:
            return GMPYInteger(a.numerator)

    def from_QQ_python(K1, a, K0):
        if a.denominator == 1:
            return GMPYInteger(a.numerator)

    def from_FF_gmpy(K1, a, K0):
        return a.to_int()

    def from_ZZ_gmpy(K1, a, K0):
        return a

    def from_QQ_gmpy(K1, a, K0):
        if a.denominator == 1:
            return a.numerator

    def from_RealField(K1, a, K0):
        p, q = K0.to_rational(a)

        if q == 1:
            return GMPYInteger(p)

    def from_GaussianIntegerRing(K1, a, K0):
        if a.y == 0:
            return a.x

    def gcdex(self, a, b):
        h, s, t = gmpy_gcdex(a, b)
        return s, t, h

    def gcd(self, a, b):
        return gmpy_gcd(a, b)

    def lcm(self, a, b):
        return gmpy_lcm(a, b)

    def sqrt(self, a):
        return gmpy_sqrt(a)

    def factorial(self, a):
        return gmpy_factorial(a)
