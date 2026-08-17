
from __future__ import print_function, division

from sympy.polys.domains.domain import Domain
from sympy.utilities import public

@public
class SimpleDomain(Domain):

    is_Simple = True

    def inject(self, *gens):
        return self.poly_ring(*gens)
