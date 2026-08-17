
from __future__ import print_function, division

from sympy.utilities import public

@public
class DomainElement(object):

    def parent(self):
        raise NotImplementedError("abstract method")
