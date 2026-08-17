---
style: numpy
---

## all_estimators {doc}
Get a list of all estimators from `sklearn`.

    This function crawls the module and gets all classes that inherit
    from BaseEstimator. Classes that are defined in test-modules are not
    included.

    Parameters
    ----------
    type_filter : {"classifier", "regressor", "cluster", "transformer"} \
            or list of such str, default=None
        Which kind of estimators should be returned. If None, no filter is
        applied and all estimators are returned.  Possible values are
        'classifier', 'regressor', 'cluster' and 'transformer' to get
        estimators only of these specific types, or a list of these to
        get the estimators that fit at least one of the types.

    Returns
    -------
    estimators : list of tuples
        List of (name, class), where ``name`` is the class name as string
        and ``class`` is the actual type of the class.
    

## all_estimators#import:. {lead}
lazy import to avoid circular imports from sklearn.base

## all_estimators#assign:root/arg:Path(__file__).parent.parent/arg:__file__ {trail}
sklearn package

## all_estimators#with:ignore_warnings(category=FutureWarning) {lead}
Ignore deprecation warnings triggered at import time and from walking
packages

## all_estimators#with:ignore_warnings(category=FutureWarning)/for:_, module_name, _ in pkgutil.walk_packages(path=[root], prefix="sklearn.")/if:IS_PYPY and "feature_extraction" in module_name {lead}
TODO: Remove when FeatureHasher is implemented in PYPY
Skips FeatureHasher for PYPY

## all_estimators#assign:estimators~2 {lead}
get rid of abstract base classes

## all_estimators#if:type_filter is not None/if:not isinstance(type_filter, list)/else/assign:type_filter/arg:type_filter {trail}
copy

## all_estimators#return {lead}
drop duplicates, sort for reproducibility
itemgetter is used to ensure the sort does not extend to the 2nd item of
the tuple

## all_displays {doc}
Get a list of all displays from `sklearn`.

    Returns
    -------
    displays : list of tuples
        List of (name, class), where ``name`` is the display class name as
        string and ``class`` is the actual type of the class.
    

## all_displays#import:._testing {lead}
lazy import to avoid circular imports from sklearn.base

## all_displays#assign:root/arg:Path(__file__).parent.parent/arg:__file__ {trail}
sklearn package

## all_displays#with:ignore_warnings(category=FutureWarning) {lead}
Ignore deprecation warnings triggered at import time and from walking
packages

## all_functions {doc}
Get a list of all functions from `sklearn`.

    Returns
    -------
    functions : list of tuples
        List of (name, function), where ``name`` is the function name as
        string and ``function`` is the actual function.
    

## all_functions#import:._testing {lead}
lazy import to avoid circular imports from sklearn.base

## all_functions#assign:root/arg:Path(__file__).parent.parent/arg:__file__ {trail}
sklearn package

## all_functions#with:ignore_warnings(category=FutureWarning) {lead}
Ignore deprecation warnings triggered at import time and from walking
packages

## all_functions#return {lead}
drop duplicates, sort for reproducibility
itemgetter is used to ensure the sort does not extend to the 2nd item of
the tuple
