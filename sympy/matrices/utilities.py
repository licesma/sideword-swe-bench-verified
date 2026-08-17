from contextlib import contextmanager
from threading import local

from sympy.core.function import expand_mul
from sympy.simplify.simplify import dotprodsimp as _dotprodsimp


class DotProdSimpState(local):
    def __init__(self):
        self.state = None

_dotprodsimp_state = DotProdSimpState()

@contextmanager
def dotprodsimp(x):
    old = _dotprodsimp_state.state

    try:
        _dotprodsimp_state.state = x
        yield
    finally:
        _dotprodsimp_state.state = old

def _get_intermediate_simp(deffunc=lambda x: x, offfunc=lambda x: x,
        onfunc=_dotprodsimp, dotprodsimp=None):

    if dotprodsimp is False or _dotprodsimp_state.state is False:
        return offfunc
    if dotprodsimp is True or _dotprodsimp_state.state is True:
        return onfunc

    return deffunc

def _get_intermediate_simp_bool(default=False, dotprodsimp=None):

    return _get_intermediate_simp(default, False, True, dotprodsimp)


def _iszero(x):
    return getattr(x, 'is_zero', None)


def _is_zero_after_expand_mul(x):
    return expand_mul(x) == 0
