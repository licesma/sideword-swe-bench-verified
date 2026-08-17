---
style: numpy
---

## <module> {doc}
Incremental Principal Components Analysis.

## <module>#import:numpy {lead}
Author: Kyle Kastner <kastnerkyle@gmail.com>
        Giorgio Patrini
License: BSD 3 clause

## IncrementalPCA.fit {doc}
Fit the model with X, using minibatches of size batch_size.

        Parameters
        ----------
        X : array-like or sparse matrix, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples and
            n_features is the number of features.

        y : Ignored

        Returns
        -------
        self : object
            Returns the instance itself.
        

## IncrementalPCA.partial_fit {doc}
Incremental fit with X. All of X is processed as a single batch.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples and
            n_features is the number of features.
        check_input : bool
            Run check_array on X.

        y : Ignored

        Returns
        -------
        self : object
            Returns the instance itself.
        

## IncrementalPCA.partial_fit#if:not hasattr(self, 'n_samples_seen_') {lead}
This is the first partial_fit

## IncrementalPCA.partial_fit#assign:col_mean, col_var, n_total_samples {lead}
Update stats - they are 0 if this is the fisrt step

## IncrementalPCA.partial_fit#if:self.n_samples_seen_ == 0 {lead}
Whitening

## IncrementalPCA.partial_fit#if:self.n_samples_seen_ == 0/assign:X {lead}
If it is the first step, simply whiten X

## IncrementalPCA.partial_fit#if:self.n_samples_seen_ == 0/else/assign:mean_correction {lead}
Build matrix of combined previous basis and new data
