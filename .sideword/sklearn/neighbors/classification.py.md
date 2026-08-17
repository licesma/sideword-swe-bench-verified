---
style: numpy
---

## <module> {doc}
Nearest Neighbor Classification

## <module>#import:numpy {lead}
Authors: Jake Vanderplas <vanderplas@astro.washington.edu>
         Fabian Pedregosa <fabian.pedregosa@inria.fr>
         Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Sparseness support by Lars Buitinck
         Multi-output support by Arnaud Joly <a.joly@ulg.ac.be>

License: BSD 3 clause (C) INRIA, University of Amsterdam

## KNeighborsClassifier.predict {doc}
Predict the class labels for the provided data

        Parameters
        ----------
        X : array-like, shape (n_query, n_features), \
                or (n_query, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of shape [n_samples] or [n_samples, n_outputs]
            Class labels for each data sample.
        

## KNeighborsClassifier.predict_proba {doc}
Return probability estimates for the test data X.

        Parameters
        ----------
        X : array-like, shape (n_query, n_features), \
                or (n_query, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        p : array of shape = [n_samples, n_classes], or a list of n_outputs
            of such arrays if n_outputs > 1.
            The class probabilities of the input samples. Classes are ordered
            by lexicographic order.
        

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/for:i, idx in enumerate(pred_labels.T) {lead}
a simple ':' index doesn't work right

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/for:i, idx in enumerate(pred_labels.T) {trail}
loop is O(n_neighbors)

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/assign:normalizer {lead}
normalize 'votes' into real [0,1] probabilities

## RadiusNeighborsClassifier.predict {doc}
Predict the class labels for the provided data

        Parameters
        ----------
        X : array-like, shape (n_query, n_features), \
                or (n_query, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of shape [n_samples] or [n_samples, n_outputs]
            Class labels for each data sample.

        
