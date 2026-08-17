---
style: numpy
---

## <module> {doc}
Nearest Neighbors graph functions

## <module>#import:.base~1 {lead}
Author: Jake Vanderplas <vanderplas@astro.washington.edu>
        Tom Dupre la Tour

License: BSD 3 clause (C) INRIA, University of Amsterdam

## _check_params {doc}
Check the validity of the input parameters

## _query_include_self {doc}
Return the query based on include_self param

## _query_include_self#if:not include_self {lead}
it does not include each sample as its own neighbors

## KNeighborsTransformer.transform {doc}
Computes the (weighted) graph of Neighbors for points in X

        Parameters
        ----------
        X : array-like of shape (n_samples_transform, n_features)
            Sample data

        Returns
        -------
        Xt : CSR sparse graph of shape (n_samples_transform, n_samples_fit)
            Xt[i, j] is assigned the weight of edge that connects i to j.
            Only the neighbors have an explicit value.
            The diagonal is always explicit.
        

## KNeighborsTransformer.fit_transform {doc}
Fit to data, then transform it.

        Fits transformer to X and y with optional parameters fit_params
        and returns a transformed version of X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training set.

        y : ignored

        Returns
        -------
        Xt : CSR sparse graph of shape (n_samples, n_samples)
            Xt[i, j] is assigned the weight of edge that connects i to j.
            Only the neighbors have an explicit value.
            The diagonal is always explicit.
        

## RadiusNeighborsTransformer.transform {doc}
Computes the (weighted) graph of Neighbors for points in X

        Parameters
        ----------
        X : array-like of shape (n_samples_transform, n_features)
            Sample data

        Returns
        -------
        Xt : CSR sparse graph of shape (n_samples_transform, n_samples_fit)
            Xt[i, j] is assigned the weight of edge that connects i to j.
            Only the neighbors have an explicit value.
            The diagonal is always explicit.
        

## RadiusNeighborsTransformer.fit_transform {doc}
Fit to data, then transform it.

        Fits transformer to X and y with optional parameters fit_params
        and returns a transformed version of X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training set.

        y : ignored

        Returns
        -------
        Xt : CSR sparse graph, shape (n_samples, n_samples)
            Xt[i, j] is assigned the weight of edge that connects i to j.
            Only the neighbors have an explicit value.
            The diagonal is always explicit.
        
