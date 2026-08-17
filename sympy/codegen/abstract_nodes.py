

from sympy.core.containers import Tuple


class List(Tuple):
    def __eq__(self, other):
        if isinstance(other, list):
            return self == List(*other)
        else:
            return self.args == other
