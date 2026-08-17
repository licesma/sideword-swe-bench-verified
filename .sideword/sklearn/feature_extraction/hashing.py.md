---
style: numpy
---

## <module> {lead}
Author: Lars Buitinck
License: BSD 3 clause

## _iteritems {doc}
Like d.iteritems, but accepts any collections.Mapping.

## FeatureHasher._validate_params#if:not isinstance(n_features, (numbers.Integral, np.integer)) {lead}
strangely, np.int16 instances are not instances of Integral,
while np.int64 instances are...

## FeatureHasher.fit {doc}
No-op.

        This method doesn't do anything. It exists purely for compatibility
        with the scikit-learn transformer API.

        Parameters
        ----------
        X : array-like

        Returns
        -------
        self : FeatureHasher

        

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
        X : scipy.sparse matrix, shape = (n_samples, self.n_features)
            Feature matrix, for use with estimators or further transformers.

        

## FeatureHasher.transform#call:X.sum_duplicates {trail}
also sorts the indices
