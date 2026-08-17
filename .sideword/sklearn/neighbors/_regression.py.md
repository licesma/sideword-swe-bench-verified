---
style: numpy
---

## <module> {doc}
Nearest Neighbor Regression.

## <module>#import:warnings {lead}
Authors: Jake Vanderplas <vanderplas@astro.washington.edu>
         Fabian Pedregosa <fabian.pedregosa@inria.fr>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Sparseness support by Lars Buitinck
         Multi-output support by Arnaud Joly <a.joly@ulg.ac.be>
         Empty radius support by Andreas Bjerre-Nielsen

License: BSD 3 clause (C) INRIA, University of Amsterdam,
                          University of Copenhagen

## KNeighborsRegressor._more_tags#return {lead}
For cross-validation routines to split data correctly

## KNeighborsRegressor.fit {doc}
Fit the k-nearest neighbors regressor from the training dataset.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
                (n_samples, n_samples) if metric='precomputed'
            Training data.

        y : {array-like, sparse matrix} of shape (n_samples,) or \
                (n_samples, n_outputs)
            Target values.

        Returns
        -------
        self : KNeighborsRegressor
            The fitted k-nearest neighbors regressor.
        

## KNeighborsRegressor.predict {doc}
Predict the target for the provided data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : ndarray of shape (n_queries,) or (n_queries, n_outputs), dtype=int
            Target values.
        

## KNeighborsRegressor.predict#if:self.weights == "uniform"/assign:neigh_ind {lead}
In that case, we do not need the distances to perform
the weighting so we do not compute them.

## RadiusNeighborsRegressor.fit {doc}
Fit the radius neighbors regressor from the training dataset.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
                (n_samples, n_samples) if metric='precomputed'
            Training data.

        y : {array-like, sparse matrix} of shape (n_samples,) or \
                (n_samples, n_outputs)
            Target values.

        Returns
        -------
        self : RadiusNeighborsRegressor
            The fitted radius neighbors regressor.
        

## RadiusNeighborsRegressor.predict {doc}
Predict the target for the provided data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : ndarray of shape (n_queries,) or (n_queries, n_outputs), \
                dtype=double
            Target values.
        
