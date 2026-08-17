---
style: plain
---

## <module> {doc}

    Sphinx
    ~~~~~~

    The Sphinx documentation toolchain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:os~1 {lead}
Keep this file executable as-is in Python 3!
(Otherwise getting the version out of it from setup.py is impossible.)

## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:'PYTHONWARNINGS' not in os.environ {lead}
by default, all DeprecationWarning under sphinx package will be emit.
Users can avoid this by using environment variable: PYTHONWARNINGS=

## <module>#call:warnings.filterwarnings {lead}
docutils.io using mode='rU' for open

## __released__ {trail}
used when Sphinx builds its own docs

## version_info {lead}
: Version info for better programmatic use.
:
: A tuple of five elements; for Sphinx version 1.2.1 beta 3 this would be
: ``(1, 2, 1, 'beta', 3)``. The fourth element can be one of: ``alpha``,
: ``beta``, ``rc``, ``final``. ``final`` always has 0 as the last element.
:
: .. versionadded:: 1.2
:    Before version 1.2, check the string ``sphinx.__version__``.

## __display_version__ {trail}
used for command line version

## <module>#if:__version__.endswith('+')/assign:__display_version__ {lead}
try to find out the commit hash if checked out from git, and append
it to __version__ (since we use this value from setup.py, it gets
automatically propagated to an installed copy as well)

## <module>#if:__version__.endswith('+')/assign:__version__ {trail}
remove '+' for PEP-440 version spec.
