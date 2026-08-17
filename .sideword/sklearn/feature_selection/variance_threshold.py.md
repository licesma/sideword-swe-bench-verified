---
style: numpy
---

## <module> {lead}
Author: Lars Buitinck
License: 3-clause BSD

## VarianceThreshold.fit {doc}
Learn empirical variances from X.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Sample vectors from which to compute variances.

        y : any
            Ignored. This parameter exists only for compatibility with
            sklearn.pipeline.Pipeline.

        Returns
        -------
        self
        

## VarianceThreshold.fit#if:hasattr(X, "toarray") {trail}
sparse matrix

## VarianceThreshold.fit#if:self.threshold == 0/assign:self.variances_ {lead}
Use peak-to-peak to avoid numeric precision issues
for constant features
