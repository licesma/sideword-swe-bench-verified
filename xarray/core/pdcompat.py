








from distutils.version import LooseVersion

import pandas as pd

if LooseVersion(pd.__version__) < "0.25.0":
    Panel = pd.Panel
else:

    class Panel:  # type: ignore
        pass


def count_not_none(*args) -> int:
    return sum(arg is not None for arg in args)
