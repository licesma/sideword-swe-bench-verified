---
style: numpy
---

## <module> {doc}
Nearest Neighbor Regression

## <module>#import:warnings {lead}
Authors: Jake Vanderplas <vanderplas@astro.washington.edu>
         Fabian Pedregosa <fabian.pedregosa@inria.fr>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Sparseness support by Lars Buitinck
         Multi-output support by Arnaud Joly <a.joly@ulg.ac.be>
         Empty radius support by Andreas Bjerre-Nielsen

License: BSD 3 clause (C) INRIA, University of Amsterdam,
                          University of Copenhagen

## KNeighborsRegressor.predict {doc}
Predict the target for the provided data

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of int, shape = [n_queries] or [n_queries, n_outputs]
            Target values
        

## RadiusNeighborsRegressor.predict {doc}
Predict the target for the provided data

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of float, shape = [n_queries] or [n_queries, n_outputs]
            Target values
        
