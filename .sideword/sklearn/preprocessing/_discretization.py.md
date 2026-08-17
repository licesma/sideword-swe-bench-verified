---
style: numpy
---

## <module> {lead}
Author: Henry Lin <hlin117@gmail.com>
        Tom Dupré la Tour

## <module>#import:numbers {lead}
License: BSD

## KBinsDiscretizer.fit {doc}
Fits the estimator.

        Parameters
        ----------
        X : numeric array-like, shape (n_samples, n_features)
            Data to be discretized.

        y : ignored

        Returns
        -------
        self
        

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == 'uniform'/elif:self.strategy == 'kmeans'/import:..cluster/item:KMeans {trail}
fixes import loops

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == 'uniform'/elif:self.strategy == 'kmeans'/assign:uniform_edges {lead}
Deterministic initialization with uniform spacing

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == 'uniform'/elif:self.strategy == 'kmeans'/assign:km {lead}
1D k-means procedure

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy == 'uniform'/elif:self.strategy == 'kmeans'/call:centers.sort {lead}
Must sort, centers may be unsorted even with sorted init

## KBinsDiscretizer.fit#for:jj in range(n_features)/if:self.strategy in ('quantile', 'kmeans') {lead}
Remove bins whose width are too small (i.e., <= 1e-8)

## KBinsDiscretizer.fit#if:'onehot' in self.encode/call:self._encoder.fit {lead}
Fit the OneHotEncoder with toy datasets
so that it's ready for use after the KBinsDiscretizer is fitted

## KBinsDiscretizer._validate_n_bins {doc}
Returns n_bins_, the number of bins per feature.
        

## KBinsDiscretizer.transform {doc}
Discretizes the data.

        Parameters
        ----------
        X : numeric array-like, shape (n_samples, n_features)
            Data to be discretized.

        Returns
        -------
        Xt : numeric array-like or sparse matrix
            Data in the binned space.
        

## KBinsDiscretizer.transform#for:jj in range(Xt.shape[1])/assign:rtol {lead}
Values which are close to a bin edge are susceptible to numeric
instability. Add eps to X so these values are binned correctly
with respect to their decimal truncation. See documentation of
numpy.isclose for an explanation of ``rtol`` and ``atol``.

## KBinsDiscretizer.inverse_transform {doc}
Transforms discretized data back to original feature space.

        Note that this function does not regenerate the original data
        due to discretization rounding.

        Parameters
        ----------
        Xt : numeric array-like, shape (n_sample, n_features)
            Transformed data in the binned space.

        Returns
        -------
        Xinv : numeric array-like
            Data in the original feature space.
        
