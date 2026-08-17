
import functools
import sys

from astropy.utils.decorators import deprecated

__all__ = ["override__dir__", "PYTHON_LT_3_11"]

PYTHON_LT_3_11 = sys.version_info < (3, 11)


@deprecated(
    since="v5.2",
    message=(
        "http://bugs.python.org/issue12166 is resolved. See docstring for alternatives."
    ),
)
def override__dir__(f):

    @functools.wraps(f)
    def override__dir__wrapper(self):
        members = set(object.__dir__(self))
        members.update(f(self))
        return sorted(members)

    return override__dir__wrapper
