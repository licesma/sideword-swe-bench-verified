---
style: numpy
---

## <module>#import:abc {lead}
Authors: Clay Woolam <clay@woolam.org>
         Utkarsh Upadhyay <mail@musicallyut.in>
License: BSD

## BaseLabelPropagation {doc}
Base class for label propagation module.

     Parameters
     ----------
     kernel : {'knn', 'rbf'} or callable, default='rbf'
         String identifier for kernel function to use or the kernel function
         itself. Only 'rbf' and 'knn' strings are valid inputs. The function
         passed should take two inputs, each of shape (n_samples, n_features),
         and return a (n_samples, n_samples) shaped weight matrix.

     gamma : float, default=20
         Parameter for rbf kernel.

     n_neighbors : int, default=7
         Parameter for knn kernel. Need to be strictly positive.

     alpha : float, default=1.0
         Clamping factor.

     max_iter : int, default=30
         Change maximum number of iterations allowed.

     tol : float, default=1e-3
         Convergence tolerance: threshold to consider the system at steady
         state.

    n_jobs : int, default=None
         The number of parallel jobs to run.
         ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
         ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
         for more details.
    

## BaseLabelPropagation.kernel {lead}
kernel parameters

## BaseLabelPropagation.alpha {lead}
clamping factor

## BaseLabelPropagation.predict {doc}
Perform inductive inference across the model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.

        Returns
        -------
        y : ndarray of shape (n_samples,)
            Predictions for input data.
        

## BaseLabelPropagation.predict#assign:probas {lead}
Note: since `predict` does not accept semi-supervised labels as input,
`fit(X, y).predict(X) != fit(X, y).transduction_`.
Hence, `fit_predict` is not implemented.
See https://github.com/scikit-learn/scikit-learn/pull/24898

## BaseLabelPropagation.predict_proba {doc}
Predict probability for each possible outcome.

        Compute the probability estimates for each single sample in X
        and each possible outcome seen during training (categorical
        distribution).

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.

        Returns
        -------
        probabilities : ndarray of shape (n_samples, n_classes)
            Normalized probability distributions across
            class labels.
        

## BaseLabelPropagation.fit {doc}
Fit a semi-supervised label propagation model to X.

        The input samples (labeled and unlabeled) are provided by matrix X,
        and target labels are provided by matrix y. We conventionally apply the
        label -1 to unlabeled samples in matrix y in a semi-supervised
        classification.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target class values with unlabeled points marked as -1.
            All unlabeled samples will be transductively assigned labels
            internally, which are stored in `transduction_`.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## BaseLabelPropagation.fit#assign:graph_matrix {lead}
actual graph construction (implementations should override this)

## BaseLabelPropagation.fit#assign:classes~1 {lead}
label construction
construct a categorical distribution for classification only

## BaseLabelPropagation.label_distributions_ {lead}
initialize distributions

## BaseLabelPropagation.fit#if:self._variant == "propagation"/assign:y_static[unlabeled] {lead}
LabelPropagation

## BaseLabelPropagation.fit#if:self._variant == "propagation"/else/assign:y_static {lead}
LabelSpreading

## BaseLabelPropagation.fit#for:self.n_iter_ in range(self.max_iter)/if:self._variant == "propagation"/else/assign:self.label_distributions_ {lead}
clamp

## BaseLabelPropagation.fit#assign:transduction {lead}
set the transduction item

## LabelPropagation._build_graph {doc}
Matrix representing a fully connected graph between each sample

        This basic implementation creates a non-stochastic affinity matrix, so
        class distributions will exceed 1 (normalization may be desired).
        

## LabelPropagation.fit {doc}
Fit a semi-supervised label propagation model to X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target class values with unlabeled points marked as -1.
            All unlabeled samples will be transductively assigned labels
            internally, which are stored in `transduction_`.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## LabelSpreading.__init__#call:super().__init__ {lead}
this one has different base parameters

## LabelSpreading._build_graph {doc}
Graph matrix for Label Spreading computes the graph laplacian

## LabelSpreading._build_graph#if:self.kernel == "knn" {lead}
compute affinity matrix (or gram matrix)

## LabelSpreading._build_graph#if:sparse.isspmatrix(laplacian)/else/assign:laplacian.flat[:: n_samples + 1] {trail}
set diag to 0.0
