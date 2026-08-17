import itertools

from .config import codata, iaudata
from .constant import Constant

for _nm, _c in itertools.chain(sorted(vars(codata).items()),
                               sorted(vars(iaudata).items())):
    if (isinstance(_c, Constant) and _c.abbrev not in locals()
            and _c.system in ['esu', 'gauss', 'emu']):
        locals()[_c.abbrev] = _c
