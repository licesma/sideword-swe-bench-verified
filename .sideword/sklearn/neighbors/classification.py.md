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
Predict the class labels for the provided data.

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of shape [n_queries] or [n_queries, n_outputs]
            Class labels for each data sample.
        

## KNeighborsClassifier.predict_proba {doc}
Return probability estimates for the test data X.

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        p : array of shape = [n_queries, n_classes], or a list of n_outputs
            of such arrays if n_outputs > 1.
            The class probabilities of the input samples. Classes are ordered
            by lexicographic order.
        

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/for:i, idx in enumerate(pred_labels.T) {lead}
a simple ':' index doesn't work right

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/for:i, idx in enumerate(pred_labels.T) {trail}
loop is O(n_neighbors)

## KNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/assign:normalizer {lead}
normalize 'votes' into real [0,1] probabilities

## RadiusNeighborsClassifier.fit {doc}
Fit the model using X as training data and y as target values

        Parameters
        ----------
        X : {array-like, sparse matrix, BallTree, KDTree}
            Training data. If array or matrix, shape [n_samples, n_features],
            or [n_samples, n_samples] if metric='precomputed'.

        y : {array-like, sparse matrix}
            Target values of shape = [n_samples] or [n_samples, n_outputs]

        

## RadiusNeighborsClassifier.fit#if:self.outlier_label is None/elif:self.outlier_label == 'most_frequent'/for:k, classes_k in enumerate(classes_) {lead}
iterate over multi-output, get the most frequest label for each
output.

## RadiusNeighborsClassifier.fit#if:self.outlier_label is None/else/for:classes, label in zip(classes_, outlier_label_)/if:_is_arraylike(label) and not isinstance(label, string_types)/raise:TypeError {lead}
ensure the outlier lable for each output is a scalar.

## RadiusNeighborsClassifier.fit#if:self.outlier_label is None/else/for:classes, label in zip(classes_, outlier_label_)/if:np.append(classes, label).dtype != classes.dtype/raise:TypeError {lead}
ensure the dtype of outlier label is consistent with y.

## RadiusNeighborsClassifier.predict {doc}
Predict the class labels for the provided data.

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        y : array of shape [n_queries] or [n_queries, n_outputs]
            Class labels for each data sample.
        

## RadiusNeighborsClassifier.predict#for:k, prob in enumerate(probs)/assign:max_prob_index {lead}
iterate over multi-output, assign labels based on probabilities
of each output.

## RadiusNeighborsClassifier.predict_proba {doc}
Return probability estimates for the test data X.

        Parameters
        ----------
        X : array-like, shape (n_queries, n_features), \
                or (n_queries, n_indexed) if metric == 'precomputed'
            Test samples.

        Returns
        -------
        p : array of shape = [n_queries, n_classes], or a list of n_outputs
            of such arrays if n_outputs > 1.
            The class probabilities of the input samples. Classes are ordered
            by lexicographic order.
        

## RadiusNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_) {lead}
iterate over multi-output, measure probabilities of the k-th output.

## RadiusNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/if:weights is None {lead}
samples have different size of neighbors within the same radius

## RadiusNeighborsClassifier.predict_proba#for:k, classes_k in enumerate(classes_)/assign:normalizer {lead}
normalize 'votes' into real [0,1] probabilities
