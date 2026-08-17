from __future__ import print_function, division

from .core import exhaust, multiplex
from .traverse import top_down

def canon(*rules):
    return exhaust(multiplex(*map(top_down, rules)))
