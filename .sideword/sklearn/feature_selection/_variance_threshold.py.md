---
style: numpy
---

## <module>#import:numbers {lead}
Author: Lars Buitinck
License: 3-clause BSD

## VarianceThreshold.fit {doc}
Learn empirical variances from X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Data from which to compute variances, where `n_samples` is
            the number of samples and `n_features` is the number of features.

        y : any, default=None
            Ignored. This parameter exists only for compatibility with
            sklearn.pipeline.Pipeline.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## VarianceThreshold.fit#if:hasattr(X, "toarray") {trail}
sparse matrix

## VarianceThreshold.fit#if:self.threshold == 0/assign:compare_arr {lead}
Use peak-to-peak to avoid numeric precision issues
for constant features
