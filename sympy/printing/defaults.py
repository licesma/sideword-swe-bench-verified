from __future__ import print_function, division

class DefaultPrinting(object):

    def __str__(self):
        from sympy.printing.str import sstr
        return sstr(self, order=None)

    __repr__ = __str__
