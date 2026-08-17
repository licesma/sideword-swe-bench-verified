---
style: plain
---

## <module> {doc}
The Sphinx documentation toolchain.

## <module>#import:os~1 {lead}
Keep this file executable as-is in Python 3!
(Otherwise getting the version out of it when packaging is impossible.)

## <module>#if:'PYTHONWARNINGS' not in os.environ {lead}
by default, all DeprecationWarning under sphinx package will be emit.
Users can avoid this by using environment variable: PYTHONWARNINGS=

## <module>#call:warnings.filterwarnings~1 {lead}
docutils.io using mode='rU' for open

## __display_version__ {trail}
used for command line version

## version_info {lead}
: Version info for better programmatic use.
:
: A tuple of five elements; for Sphinx version 1.2.1 beta 3 this would be
: ``(1, 2, 1, 'beta', 3)``. The fourth element can be one of: ``alpha``,
: ``beta``, ``rc``, ``final``. ``final`` always has 0 as the last element.
:
: .. versionadded:: 1.2
:    Before version 1.2, check the string ``sphinx.__version__``.

## <module>#if:_in_development/import:subprocess {lead}
Only import subprocess if needed
