
from typing import *

try:
    from typing import Annotated
except (ImportError, ModuleNotFoundError):
    try:
        from typing_extensions import Annotated
    except (ImportError, ModuleNotFoundError):

        Annotated = NotImplemented

    else:
        from typing_extensions import *

HAS_ANNOTATED = Annotated is not NotImplemented
