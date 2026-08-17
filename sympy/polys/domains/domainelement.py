

from sympy.utilities import public

@public
class DomainElement:

    def parent(self):
        raise NotImplementedError("abstract method")
