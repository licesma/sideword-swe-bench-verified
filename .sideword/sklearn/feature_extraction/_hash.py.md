---
style: numpy
---

## <module> {lead}
Author: Lars Buitinck
License: BSD 3 clause

## _iteritems {doc}
Like d.iteritems, but accepts any collections.Mapping.

## FeatureHasher._parameter_constraints#key:dtype {trail}
delegate to numpy

## FeatureHasher.fit {doc}
Only validates estimator's parameters.

        This method allows to: (i) validate the estimator's parameters and
        (ii) be consistent with the scikit-learn transformer API.

        Parameters
        ----------
        X : Ignored
            Not used, present here for API consistency by convention.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            FeatureHasher class instance.
        

## FeatureHasher.fit#call:self._validate_params {lead}
repeat input validation for grid search (which calls set_params)

## FeatureHasher.transform {doc}
Transform a sequence of instances to a scipy.sparse matrix.

        Parameters
        ----------
        raw_X : iterable over iterable over raw features, length = n_samples
            Samples. Each sample must be iterable an (e.g., a list or tuple)
            containing/generating feature names (and optionally values, see
            the input_type constructor argument) which will be hashed.
            raw_X need not support the len function, so it can be the result
            of a generator; n_samples is determined on the fly.

        Returns
        -------
        X : sparse matrix of shape (n_samples, n_features)
            Feature matrix, for use with estimators or further transformers.
        

## FeatureHasher.transform#call:X.sum_duplicates {trail}
also sorts the indices
