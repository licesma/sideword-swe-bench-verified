---
style: numpy
---

## <module> {doc}

Utility methods to print system info for debugging

adapted from :func:`pandas.show_versions`


## <module> {lead}
License: BSD 3 clause

## _get_sys_info {doc}
System information

    Return
    ------
    sys_info : dict
        system and Python version information

    

## _get_deps_info {doc}
Overview of the installed version of main dependencies

    Returns
    -------
    deps_info: dict
        version information on relevant Python libraries

    

## _get_blas_info {doc}
Information on system BLAS

    Uses the `scikit-learn` builtin method
    :func:`sklearn._build_utils.get_blas_info` which may fail from time to time

    Returns
    -------
    blas_info: dict
        system BLAS information

    

## show_versions {doc}
Print useful debugging information
