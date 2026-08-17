---
style: numpy
---

## <module> {doc}

Feature agglomeration. Base classes and functions for performing feature
agglomeration.


## <module> {lead}
Author: V. Michel, A. Gramfort
License: BSD 3 clause

## AgglomerationTransform {lead}
\##############################################################################
Mixin class for feature agglomeration.

## AgglomerationTransform {doc}

    A class for feature agglomeration via the transform interface
    

## AgglomerationTransform.transform {doc}

        Transform a new matrix using the built clustering

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features] or [n_features]
            A M by N array of M observations in N dimensions or a length
            M array of M one-dimensional observations.

        Returns
        -------
        Y : array, shape = [n_samples, n_clusters] or [n_clusters]
            The pooled values for each feature cluster.
        

## AgglomerationTransform.transform#if:self.pooling_func == np.mean and not issparse(X)/assign:nX {lead}
a fast way to compute the mean of grouped features

## AgglomerationTransform.inverse_transform {doc}

        Inverse the transformation.
        Return a vector of size nb_features with the values of Xred assigned
        to each group of features

        Parameters
        ----------
        Xred : array-like, shape=[n_samples, n_clusters] or [n_clusters,]
            The values to be assigned to each cluster of samples

        Returns
        -------
        X : array, shape=[n_samples, n_features] or [n_features]
            A vector of size n_samples with the values of Xred assigned to
            each of the cluster of samples.
        
