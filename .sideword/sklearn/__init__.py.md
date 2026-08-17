---
style: numpy
---

## <module> {doc}

Machine learning module for Python
==================================

sklearn is a Python module integrating classical machine
learning algorithms in the tightly-knit world of scientific Python
packages (numpy, scipy, matplotlib).

It aims to provide simple and efficient solutions to learning problems
that are accessible to everybody and reusable in various contexts:
machine-learning as a versatile tool for science and engineering.

See http://scikit-learn.org for complete documentation.


## get_config {doc}
Retrieve current values for configuration set by :func:`set_config`

    Returns
    -------
    config : dict
        Keys are parameter names that can be passed to :func:`set_config`.
    

## set_config {doc}
Set global scikit-learn configuration

    Parameters
    ----------
    assume_finite : bool, optional
        If True, validation for finiteness will be skipped,
        saving time, but leading to potential crashes. If
        False, validation for finiteness will be performed,
        avoiding error.
    

## <module>#call:warnings.filterwarnings {lead}
Make sure that DeprecationWarning within this package always gets printed

## __version__ {lead}
PEP0440 compatible formatted version, see:
https://www.python.org/dev/peps/pep-0440/

Generic release markers:
  X.Y
  X.Y.Z   # For bugfix releases

Admissible pre-release markers:
  X.YaN   # Alpha release
  X.YbN   # Beta release
  X.YrcN  # Release Candidate
  X.Y     # Final release

Dev branch marker is: 'X.Y.dev' or 'X.Y.devN' where N is an integer.
'X.Y.dev0' is the canonical version of 'X.Y.dev'


## <module>#try/expr:__SKLEARN_SETUP__ {lead}
This variable is injected in the __builtins__ by the build
process. It used to enable importing subpackages of sklearn when
the binaries are not built

## <module>#if:__SKLEARN_SETUP__/call:sys.stderr.write/arg:'Partial import of sklearn during the build process.\n' {post}
We are not importing the rest of scikit-learn during the build
process, as it may not be compiled yet

## <module>#if:__SKLEARN_SETUP__/else/expr:__check_build {trail}
avoid flakes unused variable error

## __all__#item:'clone' {lead}
Non-modules:

## setup_module {doc}
Fixture for the tests to assure globally controllable seeding of RNGs

## setup_module#assign:_random_seed~1 {lead}
It could have been provided in the environment
