---
style: plain
---

## <module> {doc}
Compatibility fixes for older version of python, numpy and scipy

If you add content to this file, please give the version of the package
at which the fix is no longer needed.


## <module> {lead}
Authors: Emmanuelle Gouillart <emmanuelle.gouillart@normalesup.org>
         Gael Varoquaux <gael.varoquaux@normalesup.org>
         Fabian Pedregosa <fpedregosa@acm.org>
         Lars Buitinck

License: BSD 3 clause

## <module>#if:sp_version >= parse_version("1.4")/else/import:..externals._lobpcg {lead}
Backport of lobpcg functionality from scipy 1.4.0, can be removed
once support for sp_version < parse_version('1.4') is dropped
mypy error: Name 'lobpcg' already defined (possibly by an import)

## <module>#try/except:ImportError {trail}
SciPy < 1.8

## <module>#if:sp_version >= parse_version("1.5") {lead}
TODO: remove when the minimum scipy version is >= 1.5

## _eigh {doc}
Wrapper for `scipy.linalg.eigh` that handles the deprecation of `eigvals`.

## _percentile {lead}
Rename the `method` kwarg to `interpolation` for NumPy < 1.22, because
`interpolation` kwarg was deprecated in favor of `method` in NumPy >= 1.22.

## <module>#if:np_version < parse_version("1.22")/else {trail}
>= 1.22

## _get_threadpool_controller {lead}
compatibility fix for threadpoolctl >= 3.0.0
since version 3 it's possible to setup a global threadpool controller to avoid
looping through all loaded shared libraries each time.
the global controller is created during the first call to threadpoolctl.

## _mode {lead}
TODO: Remove when SciPy 1.11 is the minimum supported version

## _mode#if:sp_version >= parse_version("1.9.0")/if:sp_version >= parse_version("1.10.999")/if:axis is None {lead}
scipy.stats.mode has changed returned array shape with axis=None
and keepdims=True, see https://github.com/scipy/scipy/pull/17561

## _open_text {lead}
\##############################################################################
Backport of Python 3.9's importlib.resources
TODO: Remove when Python 3.9 is the minimum supported version
