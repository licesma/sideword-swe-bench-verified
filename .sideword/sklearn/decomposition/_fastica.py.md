---
style: numpy
---

## <module> {doc}

Python implementation of the fast ICA algorithms.

Reference: Tables 8.3 and 8.4 page 196 in the book:
Independent Component Analysis, by  Hyvarinen et al.


## <module>#import:warnings {lead}
Authors: Pierre Lafaye de Micheaux, Stefan van der Walt, Gael Varoquaux,
         Bertrand Thirion, Alexandre Gramfort, Denis A. Engemann
License: BSD 3 clause

## _gs_decorrelation {doc}

    Orthonormalize w wrt the first j rows of W.

    Parameters
    ----------
    w : ndarray of shape (n,)
        Array to be orthogonalized

    W : ndarray of shape (p, n)
        Null space definition

    j : int < p
        The no of (from the first) rows of Null space W wrt which w is
        orthogonalized.

    Notes
    -----
    Assumes that W is orthogonal
    w changed in place
    

## _sym_decorrelation {doc}
Symmetric decorrelation
    i.e. W <- (W * W.T) ^{-1/2} * W
    

## _sym_decorrelation#assign:s {lead}
Avoid sqrt of negative values because of rounding errors. Note that
np.sqrt(tiny) is larger than tiny and therefore this clipping also
prevents division by zero in the next step.

## _sym_decorrelation#return {lead}
u (resp. s) contains the eigenvectors (resp. square roots of
the eigenvalues) of W * W.T

## _ica_def {doc}
Deflationary FastICA using fun approx to neg-entropy function

    Used internally by FastICA.
    

## _ica_def#for:j in range(n_components) {lead}
j is the index of the extracted component

## _ica_par {doc}
Parallel FastICA.

    Used internally by FastICA --main loop

    

## _ica_par#for:ii in range(max_iter)/assign:lim {lead}
builtin max, abs are faster than numpy counter parts.
np.einsum allows having the lowest memory footprint.
It is faster than np.diag(np.dot(W1, W.T)).

## _logcosh {lead}
Some standard non-linear functions.
XXX: these should be optimized, as they can be a bottleneck.

## _logcosh#assign:alpha/arg:"alpha" {trail}
comment it out?

## _logcosh#assign:gx/arg:x~1 {trail}
apply the tanh inplace

## _logcosh#for:i, gx_i in enumerate(gx) {lead}
XXX compute in chunks to avoid extra allocation

## _logcosh#for:i, gx_i in enumerate(gx) {trail}
please don't vectorize.

## fastica {doc}
Perform Fast Independent Component Analysis.

    The implementation is based on [1]_.

    Read more in the :ref:`User Guide <ICA>`.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Training vector, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    n_components : int, default=None
        Number of components to use. If None is passed, all are used.

    algorithm : {'parallel', 'deflation'}, default='parallel'
        Specify which algorithm to use for FastICA.

    whiten : str or bool, default="warn"
        Specify the whitening strategy to use.

        - If 'arbitrary-variance' (default), a whitening with variance
          arbitrary is used.
        - If 'unit-variance', the whitening matrix is rescaled to ensure that
          each recovered source has unit variance.
        - If False, the data is already considered to be whitened, and no
          whitening is performed.

        .. deprecated:: 1.1
            Starting in v1.3, `whiten='unit-variance'` will be used by default.
            `whiten=True` is deprecated from 1.1 and will raise ValueError in 1.3.
            Use `whiten=arbitrary-variance` instead.

    fun : {'logcosh', 'exp', 'cube'} or callable, default='logcosh'
        The functional form of the G function used in the
        approximation to neg-entropy. Could be either 'logcosh', 'exp',
        or 'cube'.
        You can also provide your own function. It should return a tuple
        containing the value of the function, and of its derivative, in the
        point. The derivative should be averaged along its last dimension.
        Example::

            def my_g(x):
                return x ** 3, (3 * x ** 2).mean(axis=-1)

    fun_args : dict, default=None
        Arguments to send to the functional form.
        If empty or None and if fun='logcosh', fun_args will take value
        {'alpha' : 1.0}.

    max_iter : int, default=200
        Maximum number of iterations to perform.

    tol : float, default=1e-4
        A positive scalar giving the tolerance at which the
        un-mixing matrix is considered to have converged.

    w_init : ndarray of shape (n_components, n_components), default=None
        Initial un-mixing array. If `w_init=None`, then an array of values
        drawn from a normal distribution is used.

    whiten_solver : {"eigh", "svd"}, default="svd"
        The solver to use for whitening.

        - "svd" is more stable numerically if the problem is degenerate, and
          often faster when `n_samples <= n_features`.

        - "eigh" is generally more memory efficient when
          `n_samples >= n_features`, and can be faster when
          `n_samples >= 50 * n_features`.

        .. versionadded:: 1.2

    random_state : int, RandomState instance or None, default=None
        Used to initialize ``w_init`` when not specified, with a
        normal distribution. Pass an int, for reproducible results
        across multiple function calls.
        See :term:`Glossary <random_state>`.

    return_X_mean : bool, default=False
        If True, X_mean is returned too.

    compute_sources : bool, default=True
        If False, sources are not computed, but only the rotation matrix.
        This can save memory when working with big data. Defaults to True.

    return_n_iter : bool, default=False
        Whether or not to return the number of iterations.

    Returns
    -------
    K : ndarray of shape (n_components, n_features) or None
        If whiten is 'True', K is the pre-whitening matrix that projects data
        onto the first n_components principal components. If whiten is 'False',
        K is 'None'.

    W : ndarray of shape (n_components, n_components)
        The square matrix that unmixes the data after whitening.
        The mixing matrix is the pseudo-inverse of matrix ``W K``
        if K is not None, else it is the inverse of W.

    S : ndarray of shape (n_samples, n_components) or None
        Estimated source matrix.

    X_mean : ndarray of shape (n_features,)
        The mean over features. Returned only if return_X_mean is True.

    n_iter : int
        If the algorithm is "deflation", n_iter is the
        maximum number of iterations run across all components. Else
        they are just the number of iterations taken to converge. This is
        returned only when return_n_iter is set to `True`.

    Notes
    -----
    The data matrix X is considered to be a linear combination of
    non-Gaussian (independent) components i.e. X = AS where columns of S
    contain the independent components and A is a linear mixing
    matrix. In short ICA attempts to `un-mix' the data by estimating an
    un-mixing matrix W where ``S = W K X.``
    While FastICA was proposed to estimate as many sources
    as features, it is possible to estimate less by setting
    n_components < n_features. It this case K is not a square matrix
    and the estimated A is the pseudo-inverse of ``W K``.

    This implementation was originally made for data of shape
    [n_features, n_samples]. Now the input is transposed
    before the algorithm is applied. This makes it slightly
    faster for Fortran-ordered input.

    References
    ----------
    .. [1] A. Hyvarinen and E. Oja, "Fast Independent Component Analysis",
           Algorithms and Applications, Neural Networks, 13(4-5), 2000,
           pp. 411-430.
    

## FastICA._fit_transform {doc}
Fit the model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        compute_sources : bool, default=False
            If False, sources are not computes but only the rotation matrix.
            This can save memory when working with big data. Defaults to False.

        Returns
        -------
        S : ndarray of shape (n_samples, n_components) or None
            Sources matrix. `None` if `compute_sources` is `False`.
        

## FastICA._fit_transform#if:self._whiten~1/assign:X_mean {lead}
Centering the features of X

## FastICA._fit_transform#if:self._whiten~1/if:self.whiten_solver == "eigh" {lead}
Whitening and preprocessing by PCA

## FastICA._fit_transform#if:self._whiten~1/if:self.whiten_solver == "eigh"/assign:d, u~1 {lead}
Faster when num_samples >> n_features

## FastICA._fit_transform#if:self._whiten~1/if:self.whiten_solver == "eigh"/assign:d[degenerate_idx] {trail}
For numerical issues

## FastICA._fit_transform#if:self._whiten~1/assign:u {lead}
Give consistent eigenvectors for both svd solvers

## FastICA._fit_transform#if:self._whiten~1/assign:K {trail}
see (6.33) p.140

## FastICA._fit_transform#if:self._whiten~1/assign:X1~2 {lead}
see (13.6) p.267 Here X1 is white and data
in X has been projected onto a subspace by PCA

## FastICA._fit_transform#if:self._whiten~1/else/assign:X1 {lead}
X must be casted to floats to avoid typing issues with numpy
2.0 and the line below

## FastICA._fit_transform#if:self._whiten~1/else/assign:X1/arg:XT {trail}
copy has been taken care of

## FastICA.fit_transform {doc}
Fit the model and recover the sources from X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Estimated sources obtained by transforming the data with the
            estimated unmixing matrix.
        

## FastICA.fit {doc}
Fit the model to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## FastICA.transform {doc}
Recover the sources from X (apply the unmixing matrix).

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Data to transform, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        copy : bool, default=True
            If False, data passed to fit can be overwritten. Defaults to True.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components)
            Estimated sources obtained by transforming the data with the
            estimated unmixing matrix.
        

## FastICA.inverse_transform {doc}
Transform the sources back to the mixed data (apply mixing matrix).

        Parameters
        ----------
        X : array-like of shape (n_samples, n_components)
            Sources, where `n_samples` is the number of samples
            and `n_components` is the number of components.
        copy : bool, default=True
            If False, data passed to fit are overwritten. Defaults to True.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_features)
            Reconstructed data obtained with the mixing matrix.
        

## FastICA._n_features_out {doc}
Number of transformed output features.
