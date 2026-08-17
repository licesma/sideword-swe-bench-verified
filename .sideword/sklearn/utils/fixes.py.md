---
style: numpy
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

## <module>#try {trail}
SciPy >= 0.19

## <module>#if:sp_version >= (1, 4)/else/import:..externals._lobpcg {lead}
Backport of lobpcg functionality from scipy 1.4.0, can be removed
once support for sp_version < (1, 4) is dropped

## <module>#if:sp_version >= (1, 3)/import:..externals._scipy_linalg {lead}
Preserves earlier default choice of pinvh cutoff `cond` value.
Can be removed once issue #14055 is fully addressed.

## _argmax~1 {post}
Backport of argmax functionality from scipy 0.19.1, can be removed
once support for scipy 0.18 and below is dropped

## _arg_min_or_max#if:axis is None {lead}
validateaxis(axis)

## parallel_helper {doc}
Workaround for Python 2 limitations of pickling instance methods

    Parameters
    ----------
    obj
    methodname
    *args
    **kwargs

    

## MaskedArray.__getstate__ {lead}
Before numpy 1.12, np.ma.MaskedArray object is not picklable
This fix is needed to make our model_selection.GridSearchCV
picklable as the ``cv_results_`` param uses MaskedArray

## MaskedArray.__getstate__ {doc}
Return the internal state of the masked array, for pickling
            purposes.

            

## <module>#if:np_version < (1, 13) {lead}
Fix for behavior inconsistency on numpy.equal for object dtypes.
For numpy versions < 1.13, numpy.equal tests element-wise identity of objects
instead of equality. This fix returns the mask of NaNs in an array of
numerical or object values for all numpy versions.

## _astype_copy_false {lead}
TODO: replace by copy=False, when only scipy > 1.1 is supported.

## _astype_copy_false {doc}
Returns the copy=False parameter for
    {ndarray, csr_matrix, csc_matrix}.astype when possible,
    otherwise don't specify
    

## _joblib_parallel_args {doc}
Set joblib.Parallel arguments in a compatible way for 0.11 and 0.12+

    For joblib 0.11 this maps both ``prefer`` and ``require`` parameters to
    a specific ``backend``.

    Parameters
    ----------

    prefer : str in {'processes', 'threads'} or None
        Soft hint to choose the default backend if no specific backend
        was selected with the parallel_backend context manager.

    require : 'sharedmem' or None
        Hard condstraint to select the backend. If set to 'sharedmem',
        the selected backend will be single-host and thread-based even
        if the user asked for a non-thread based backend with
        parallel_backend.

    See joblib.Parallel documentation for more details
    
