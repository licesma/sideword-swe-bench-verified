---
style: plain
---

## <module> {doc}
Compatibility fixes for older version of python, numpy and scipy

If you add content to this file, please give the version of the package
at which the fixe is no longer needed.


## <module> {lead}
Authors: Emmanuelle Gouillart <emmanuelle.gouillart@normalesup.org>
         Gael Varoquaux <gael.varoquaux@normalesup.org>
         Fabian Pedregosa <fpedregosa@acm.org>
         Lars Buitinck

License: BSD 3 clause

## _parse_version#for:x in version_string.split('.')/try/except:ValueError/call:version.append {lead}
x may be of the form dev-1ea1592

## <module>#try~2 {lead}
Remove when minimum required NumPy >= 1.10

## divide {lead}
Compat for old versions of np.divide that do not provide support for
the dtype args

## <module>#try~3/with:warnings.catch_warnings(record=True)/call:warnings.simplefilter {lead}
Don't raise the numpy deprecation warnings that appear in
1.9, but avoid Python bug due to simplefilter('ignore')

## <module>#try~3/with:warnings.catch_warnings(record=True) {post}
in scipy < 14.0, sparse matrix min/max doesn't accept an `axis` argument
the following code is taken from the scipy 0.14 codebase

## <module>#if:sp_version < (0, 15)/import:._scipy_sparse_lsqr_backport {lead}
Backport fix for scikit-learn/scikit-learn#2986 / scipy/scipy#4142

## <module>#try~4 {trail}
SciPy >= 0.19

## _argmax~1 {post}
Backport of argmax functionality from scipy 0.19.1, can be removed
once support for scipy 0.18 and below is dropped

## _arg_min_or_max#if:axis is None {lead}
validateaxis(axis)

## parallel_helper {doc}
Workaround for Python 2 limitations of pickling instance methods

## makedirs {doc}
makedirs(name [, mode=0o777][, exist_ok=False])

        Super-mkdir; create a leaf directory and all intermediate ones.  Works
        like mkdir, except that any intermediate path segment (not just the
        rightmost) will be created if it does not exist. If the target
        directory already exists, raise an OSError if exist_ok is False.
        Otherwise no exception is raised.  This is recursive.

        

## MaskedArray.__getstate__ {lead}
Before numpy 1.12, np.ma.MaskedArray object is not picklable
This fix is needed to make our model_selection.GridSearchCV
picklable as the ``cv_results_`` param uses MaskedArray

## MaskedArray.__getstate__ {doc}
Return the internal state of the masked array, for pickling
            purposes.

            
