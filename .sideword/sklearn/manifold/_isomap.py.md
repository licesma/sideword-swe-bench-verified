---
style: numpy
---

## <module> {doc}
Isomap for manifold learning

## <module>#import:warnings {lead}
Author: Jake Vanderplas  -- <vanderplas@astro.washington.edu>
License: BSD 3 clause (C) 2011

## Isomap._fit_transform#assign:n_connected_components, labels {lead}
Compute the number of connected components, and connect the different
components to be able to compute a shortest path between all pairs
of samples in the graph.
Similar fix to cluster._agglomerative._fix_connectivity.

## Isomap._fit_transform#if:n_connected_components > 1/assign:nbg {lead}
use array validated by NearestNeighbors

## Isomap.reconstruction_error {doc}
Compute the reconstruction error for the embedding.

        Returns
        -------
        reconstruction_error : float
            Reconstruction error.

        Notes
        -----
        The cost function of an isomap embedding is

        ``E = frobenius_norm[K(D) - K(D_fit)] / n_samples``

        Where D is the matrix of distances for the input data X,
        D_fit is the matrix of distances for the output embedding X_fit,
        and K is the isomap kernel:

        ``K(D) = -0.5 * (I - 1/n_samples) * D^2 * (I - 1/n_samples)``
        

## Isomap.fit {doc}
Compute the embedding vectors for data X.

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree, NearestNeighbors}
            Sample data, shape = (n_samples, n_features), in the form of a
            numpy array, sparse matrix, precomputed tree, or NearestNeighbors
            object.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns a fitted instance of self.
        

## Isomap.fit_transform {doc}
Fit the model from data in X and transform X.

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree}
            Training vector, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        X_new : array-like, shape (n_samples, n_components)
            X transformed in the new space.
        

## Isomap.transform {doc}
Transform X.

        This is implemented by linking the points X into the graph of geodesic
        distances of the training data. First the `n_neighbors` nearest
        neighbors of X are found in the training data, and from these the
        shortest geodesic distances from each point in X to each point in
        the training data are computed in order to construct the kernel.
        The embedding of X is the projection of this kernel onto the
        embedding vectors of the training set.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_queries, n_features)
            If neighbors_algorithm='precomputed', X is assumed to be a
            distance matrix or a sparse graph of shape
            (n_queries, n_samples_fit).

        Returns
        -------
        X_new : array-like, shape (n_queries, n_components)
            X transformed in the new space.
        

## Isomap.transform#assign:n_samples_fit {lead}
Create the graph of shortest distances from X to
training data via the nearest neighbors of X.
This can be done as a single array operation, but it potentially
takes a lot of memory.  To avoid that, use a loop:
