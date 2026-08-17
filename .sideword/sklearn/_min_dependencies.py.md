---
style: plain
---

## <module> {doc}
All minimum dependencies for scikit-learn.

## <module>#if:platform.python_implementation() == "PyPy" {lead~1}
scipy and cython should by in sync with pyproject.toml

## <module>#if:platform.python_implementation() == "PyPy" {lead~2}
NumPy version should match oldest-supported-numpy for the minimum supported
Python version.
see: https://github.com/scipy/oldest-supported-numpy/blob/main/setup.cfg

## dependent_packages {lead}
'build' and 'install' is included to have structured metadata for CI.
It will NOT be included in setup's extras_require
The values are (version_spec, comma separated tags)

## dependent_packages#key:conda-lock {lead}
XXX: Pin conda-lock to the latest released version (needs manual update
from time to time)

## tag_to_packages {lead}
create inverse mapping for setuptools

## <module>#if:__name__ == "__main__" {lead}
Used by CI to get the min dependencies
