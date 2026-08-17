---
style: numpy
---

## <module> {doc}
Base class for ensemble-based estimators.

## <module>#import:abc {lead}
Authors: Gilles Louppe
License: BSD 3 clause

## _fit_single_estimator {doc}
Private function used to fit an estimator within a job.

## _set_random_states {doc}
Set fixed random_state parameters for an estimator.

    Finds all parameters ending ``random_state`` and sets them to integers
    derived from ``random_state``.

    Parameters
    ----------
    estimator : estimator supporting get/set_params
        Estimator with potential randomness managed by random_state
        parameters.

    random_state : int, RandomState instance or None, default=None
        Pseudo-random number generator to control the generation of the random
        integers. Pass an int for reproducible output across multiple function
        calls.
        See :term:`Glossary <random_state>`.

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
    estimator : object
        The base estimator from which the ensemble is built.

    n_estimators : int, default=10
        The number of estimators in the ensemble.

    estimator_params : list of str, default=tuple()
        The list of attributes to use as parameters when instantiating a
        new base estimator. If none are given, default parameters are used.

    base_estimator : object, default="deprecated"
        Use `estimator` instead.

        .. deprecated:: 1.2
            `base_estimator` is deprecated and will be removed in 1.4.
            Use `estimator` instead.

    Attributes
    ----------
    estimator_ : estimator
        The base estimator from which the ensemble is grown.

    base_estimator_ : estimator
        The base estimator from which the ensemble is grown.

        .. deprecated:: 1.2
            `base_estimator_` is deprecated and will be removed in 1.4.
            Use `estimator_` instead.

    estimators_ : list of estimators
        The collection of fitted base estimators.
    

## BaseEnsemble._required_parameters {lead}
overwrite _required_parameters from MetaEstimatorMixin

## BaseEnsemble.estimator {lead}
Set parameters

## BaseEnsemble.base_estimator {post}
Don't instantiate estimators now! Parameters of base_estimator might
still change. Eg., when grid-searching with the nested object syntax.
self.estimators_ needs to be filled by the derived classes in fit.

## BaseEnsemble._validate_estimator {doc}
Check the base estimator.

        Sets the `estimator_` attributes.
        

## BaseEnsemble.base_estimator_#decorator:deprecated {lead}
TODO(1.4): remove
mypy error: Decorated property not supported

## BaseEnsemble.base_estimator_ {doc}
Estimator used to grow the ensemble.

## BaseEnsemble.estimator_#decorator:property {lead}
TODO(1.4): remove

## BaseEnsemble.estimator_ {doc}
Estimator used to grow the ensemble.

## BaseEnsemble._make_estimator {doc}
Make and configure a copy of the `estimator_` attribute.

        Warning: This method should be used to properly instantiate new
        sub-estimators.
        

## BaseEnsemble._make_estimator#if:isinstance(estimator, BaseDecisionTree) {lead}
TODO(1.3): Remove
max_features = 'auto' would cause warnings in every call to
Tree.fit(..)

## BaseEnsemble.__len__ {doc}
Return the number of estimators in the ensemble.

## BaseEnsemble.__getitem__ {doc}
Return the index'th estimator in the ensemble.

## BaseEnsemble.__iter__ {doc}
Return iterator over estimators in the ensemble.

## _partition_estimators {doc}
Private function used to partition estimators between jobs.

## _partition_estimators#assign:n_jobs {lead}
Compute the number of jobs

## _partition_estimators#assign:n_estimators_per_job {lead}
Partition estimators between jobs

## _BaseHeterogeneousEnsemble {doc}
Base class for heterogeneous ensemble of learners.

    Parameters
    ----------
    estimators : list of (str, estimator) tuples
        The ensemble of estimators to use in the ensemble. Each element of the
        list is defined as a tuple of string (i.e. name of the estimator) and
        an estimator instance. An estimator can be set to `'drop'` using
        `set_params`.

    Attributes
    ----------
    estimators_ : list of estimators
        The elements of the estimators parameter, having been fitted on the
        training data. If an estimator has been set to `'drop'`, it will not
        appear in `estimators_`.
    

## _BaseHeterogeneousEnsemble.named_estimators {doc}
Dictionary to access any fitted sub-estimators by name.

        Returns
        -------
        :class:`~sklearn.utils.Bunch`
        

## _BaseHeterogeneousEnsemble._validate_estimators#call:self._validate_names {lead}
defined by MetaEstimatorMixin

## _BaseHeterogeneousEnsemble.set_params {doc}

        Set the parameters of an estimator from the ensemble.

        Valid parameter keys can be listed with `get_params()`. Note that you
        can directly set the parameters of the estimators contained in
        `estimators`.

        Parameters
        ----------
        **params : keyword arguments
            Specific parameters using e.g.
            `set_params(parameter_name=new_value)`. In addition, to setting the
            parameters of the estimator, the individual estimator of the
            estimators can also be set, or can be removed by setting them to
            'drop'.

        Returns
        -------
        self : object
            Estimator instance.
        

## _BaseHeterogeneousEnsemble.get_params {doc}

        Get the parameters of an estimator from the ensemble.

        Returns the parameters given in the constructor as well as the
        estimators contained within the `estimators` parameter.

        Parameters
        ----------
        deep : bool, default=True
            Setting it to True gets the various estimators and the parameters
            of the estimators as well.

        Returns
        -------
        params : dict
            Parameter and estimator names mapped to their values or parameter
            names mapped to their values.
        
