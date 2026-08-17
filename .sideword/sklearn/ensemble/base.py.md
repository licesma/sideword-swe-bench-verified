---
style: numpy
---

## <module> {doc}

Base class for ensemble-based estimators.


## <module>#import:numpy {lead}
Authors: Gilles Louppe
License: BSD 3 clause

## _parallel_fit_estimator {doc}
Private function used to fit an estimator within a job.

## _set_random_states {doc}
Sets fixed random_state parameters for an estimator

    Finds all parameters ending ``random_state`` and sets them to integers
    derived from ``random_state``.

    Parameters
    ----------

    estimator : estimator supporting get/set_params
        Estimator with potential randomness managed by random_state
        parameters.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    Notes
    -----
    This does not necessarily set *all* ``random_state`` attributes that
    control an estimator's randomness, only those accessible through
    ``estimator.get_params()``.  ``random_state``s not controlled include
    those belonging to:

        * cross-validation splitters
        * ``scipy.stats`` rvs
    

## BaseEnsemble {doc}
Base class for all ensemble classes.

    Warning: This class should not be used directly. Use derived classes
    instead.

    Parameters
    ----------
    base_estimator : object, optional (default=None)
        The base estimator from which the ensemble is built.

    n_estimators : integer
        The number of estimators in the ensemble.

    estimator_params : list of strings
        The list of attributes to use as parameters when instantiating a
        new base estimator. If none are given, default parameters are used.

    Attributes
    ----------
    base_estimator_ : estimator
        The base estimator from which the ensemble is grown.

    estimators_ : list of estimators
        The collection of fitted base estimators.
    

## BaseEnsemble._required_parameters {lead}
overwrite _required_parameters from MetaEstimatorMixin

## BaseEnsemble.base_estimator {lead}
Set parameters

## BaseEnsemble.estimator_params {post}
Don't instantiate estimators now! Parameters of base_estimator might
still change. Eg., when grid-searching with the nested object syntax.
self.estimators_ needs to be filled by the derived classes in fit.

## BaseEnsemble._validate_estimator {doc}
Check the estimator and the n_estimator attribute, set the
        `base_estimator_` attribute.

## BaseEnsemble._make_estimator {doc}
Make and configure a copy of the `base_estimator_` attribute.

        Warning: This method should be used to properly instantiate new
        sub-estimators.
        

## BaseEnsemble.__len__ {doc}
Returns the number of estimators in the ensemble.

## BaseEnsemble.__getitem__ {doc}
Returns the index'th estimator in the ensemble.

## BaseEnsemble.__iter__ {doc}
Returns iterator over estimators in the ensemble.

## _partition_estimators {doc}
Private function used to partition estimators between jobs.

## _partition_estimators#assign:n_jobs {lead}
Compute the number of jobs

## _partition_estimators#assign:n_estimators_per_job {lead}
Partition estimators between jobs
