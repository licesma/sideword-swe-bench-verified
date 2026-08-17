---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.metrics.scorer` submodule implements a flexible
interface for model selection and evaluation using
arbitrary score functions.

A scorer object is a callable that can be passed to
:class:`sklearn.model_selection.GridSearchCV` or
:func:`sklearn.model_selection.cross_val_score` as the ``scoring``
parameter, to specify how a model should be evaluated.

The signature of the call is ``(estimator, X, y)`` where ``estimator``
is the model to be evaluated, ``X`` is the test data and ``y`` is the
ground truth labeling (or ``None`` in the case of unsupervised models).


## <module>#import:abc {lead}
Authors: Andreas Mueller <amueller@ais.uni-bonn.de>
         Lars Buitinck
         Arnaud Joly <arnaud.v.joly@gmail.com>
License: Simplified BSD

## _BaseScorer._deprecation_msg {lead}
XXX After removing the deprecated scorers (v0.20) remove the
XXX deprecation_msg property again and remove __call__'s body again

## _BaseScorer._factory_args {doc}
Return non-default make_scorer arguments for repr.

## _PredictScorer.__call__ {doc}
Evaluate predicted target values for X relative to y_true.

        Parameters
        ----------
        estimator : object
            Trained estimator to use for scoring. Must have a predict_proba
            method; the output of that is used to compute the score.

        X : array-like or sparse matrix
            Test data that will be fed to estimator.predict.

        y_true : array-like
            Gold standard target values for X.

        sample_weight : array-like, optional (default=None)
            Sample weights.

        Returns
        -------
        score : float
            Score function applied to prediction of estimator on X.
        

## _ProbaScorer.__call__ {doc}
Evaluate predicted probabilities for X relative to y_true.

        Parameters
        ----------
        clf : object
            Trained classifier to use for scoring. Must have a predict_proba
            method; the output of that is used to compute the score.

        X : array-like or sparse matrix
            Test data that will be fed to clf.predict_proba.

        y : array-like
            Gold standard target values for X. These must be class labels,
            not probabilities.

        sample_weight : array-like, optional (default=None)
            Sample weights.

        Returns
        -------
        score : float
            Score function applied to prediction of estimator on X.
        

## _ThresholdScorer.__call__ {doc}
Evaluate decision function output for X relative to y_true.

        Parameters
        ----------
        clf : object
            Trained classifier to use for scoring. Must have either a
            decision_function method or a predict_proba method; the output of
            that is used to compute the score.

        X : array-like or sparse matrix
            Test data that will be fed to clf.decision_function or
            clf.predict_proba.

        y : array-like
            Gold standard target values for X. These must be class labels,
            not decision function values.

        sample_weight : array-like, optional (default=None)
            Sample weights.

        Returns
        -------
        score : float
            Score function applied to prediction of estimator on X.
        

## _ThresholdScorer.__call__#if:is_regressor(clf)/else/try/if:isinstance(y_pred, list) {lead}
For multi-output multi-class estimator

## get_scorer {doc}
Get a scorer from string

    Parameters
    ----------
    scoring : str | callable
        scoring method as string. If callable it is returned as is.

    Returns
    -------
    scorer : callable
        The scorer.
    

## get_scorer#if:isinstance(scoring, six.string_types)/try/except:KeyError/assign:valid {trail}
Don't raise here to make the error message elegant

## _passthrough_scorer {doc}
Function that wraps estimator.score

## check_scoring {doc}
Determine scorer from user options.

    A TypeError will be thrown if the estimator cannot be scored.

    Parameters
    ----------
    estimator : estimator object implementing 'fit'
        The object to use to fit the data.

    scoring : string, callable or None, optional, default: None
        A string (see model evaluation documentation) or
        a scorer callable object / function with signature
        ``scorer(estimator, X, y)``.

    allow_none : boolean, optional, default: False
        If no scoring is specified and the estimator has no score function, we
        can either return None or raise an exception.

    Returns
    -------
    scoring : callable
        A scorer callable object / function with signature
        ``scorer(estimator, X, y)``.
    

## check_scoring#if:isinstance(scoring, six.string_types)/elif:callable(scoring)/assign:module {lead}
Heuristic to ensure user has not passed a metric

## _check_multimetric_scoring {doc}
Check the scoring parameter in cases when multiple metrics are allowed

    Parameters
    ----------
    estimator : sklearn estimator instance
        The estimator for which the scoring will be applied.

    scoring : string, callable, list/tuple, dict or None, default: None
        A single string (see :ref:`scoring_parameter`) or a callable
        (see :ref:`scoring`) to evaluate the predictions on the test set.

        For evaluating multiple metrics, either give a list of (unique) strings
        or a dict with names as keys and callables as values.

        NOTE that when using custom scorers, each scorer should return a single
        value. Metric functions returning a list/array of values can be wrapped
        into multiple scorers that return one value each.

        See :ref:`multimetric_grid_search` for an example.

        If None the estimator's default scorer (if available) is used.
        The return value in that case will be ``{'score': <default_scorer>}``.
        If the estimator's default scorer is not available, a ``TypeError``
        is raised.

    Returns
    -------
    scorers_dict : dict
        A dict mapping each scorer name to its validated scorer.

    is_multimetric : bool
        True if scorer is a list/tuple or dict of callables
        False if scorer is None/str/callable
    

## explained_variance_scorer {lead}
Standard regression scores

## accuracy_scorer {lead}
Standard Classification Scores

## roc_auc_scorer {lead}
Score functions that need decision values

## neg_log_loss_scorer {lead}
Score function for probabilistic classification

## adjusted_rand_scorer {lead}
Clustering scores

## SCORERS#arg:adjusted_rand_score {lead}
Cluster metrics that use supervised evaluation
