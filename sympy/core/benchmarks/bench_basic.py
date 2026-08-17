from __future__ import print_function, division

from sympy.core import symbols, S

x, y = symbols('x,y')


def timeit_Symbol_meth_lookup():
    x.diff


def timeit_S_lookup():
    S.Exp1


def timeit_Symbol_eq_xy():
    x == y
