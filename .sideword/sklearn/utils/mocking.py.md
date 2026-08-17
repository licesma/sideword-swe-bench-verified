---
style: numpy
---

## ArraySlicingWrapper {doc}

    Parameters
    ----------
    array
    

## MockDataFrame {doc}

    Parameters
    ----------
    array
    

## MockDataFrame.__init__ {lead}
have shape and length but don't support indexing.

## MockDataFrame.iloc {lead}
ugly hack to make iloc work.

## MockDataFrame.__array__#return {lead}
Pandas data frames also are array-like: we want to make sure that
input validation in cross-validation does not try to call that
method.

## CheckingClassifier {doc}
Dummy classifier to test pipelining and meta-estimators.

    Checks some property of X and y in fit / predict.
    This allows testing whether pipelines / cross-validation or metaestimators
    changed the input.

    Parameters
    ----------
    check_y
    check_X
    foo_param
    expected_fit_params
    

## CheckingClassifier.fit {doc}

        Fit classifier

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vector, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like, shape = [n_samples] or [n_samples, n_output], optional
            Target relative to X for classification or regression;
            None for unsupervised learning.

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of the estimator
        

## CheckingClassifier.predict {doc}

        Parameters
        -----------
        T : indexable, length n_samples
        

## CheckingClassifier.score {doc}

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Input data, where n_samples is the number of samples and
            n_features is the number of features.

        Y : array-like, shape = [n_samples] or [n_samples, n_output], optional
            Target relative to X for classification or regression;
            None for unsupervised learning.
        
