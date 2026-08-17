---
style: plain
---

## <module>#try~1/except:ImportError/import:importlib_metadata {lead}
if the fallback library is missing, we are doomed.

## <module>#try~2/except:Exception/assign:__version__ {lead}
Local copy or not installed with setuptools.
Disable minimum version checks on downstream libraries.

## __all__ {lead}
A hardcoded __all__ variable is necessary to appease
`mypy --strict` running in projects that import xarray.

## __all__#item:"testing" {lead}
Sub-packages

## __all__#item:"align" {lead}
Top-level functions

## __all__#item:"CFTimeIndex" {lead}
Classes

## __all__#item:"MergeError" {lead}
Exceptions

## __all__#item:"__version__" {lead}
Constants
