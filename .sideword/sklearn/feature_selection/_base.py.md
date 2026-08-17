---
style: numpy
---

## <module> {doc}
Generic feature selection mixin

## <module>#import:warnings {lead}
Authors: G. Varoquaux, A. Gramfort, L. Buitinck, J. Nothman
License: BSD 3 clause

## SelectorMixin {doc}

    Transformer mixin that performs feature selection given a support mask

    This mixin provides a feature selector implementation with `transform` and
    `inverse_transform` functionality given an implementation of
    `_get_support_mask`.
    

## SelectorMixin.get_support {doc}

        Get a mask, or integer index, of the features selected.

        Parameters
        ----------
        indices : bool, default=False
            If True, the return value will be an array of integers, rather
            than a boolean mask.

        Returns
        -------
        support : array
            An index that selects the retained features from a feature vector.
            If `indices` is False, this is a boolean array of shape
            [# input features], in which an element is True iff its
            corresponding feature is selected for retention. If `indices` is
            True, this is an integer array of shape [# output features] whose
            values are indices into the input feature vector.
        

## SelectorMixin._get_support_mask {doc}

        Get the boolean mask indicating which features are selected

        Returns
        -------
        support : boolean array of shape [# input features]
            An element is True iff its corresponding feature is selected for
            retention.
        

## SelectorMixin.transform {doc}
Reduce X to the selected features.

        Parameters
        ----------
        X : array of shape [n_samples, n_features]
            The input samples.

        Returns
        -------
        X_r : array of shape [n_samples, n_selected_features]
            The input samples with only the selected features.
        

## SelectorMixin.transform#assign:X {lead}
note: we use _safe_tags instead of _get_tags because this is a
public Mixin.

## SelectorMixin._transform {doc}
Reduce X to the selected features.

## SelectorMixin.inverse_transform {doc}
Reverse the transformation operation.

        Parameters
        ----------
        X : array of shape [n_samples, n_selected_features]
            The input samples.

        Returns
        -------
        X_r : array of shape [n_samples, n_original_features]
            `X` with columns of zeros inserted where features would have
            been removed by :meth:`transform`.
        

## SelectorMixin.inverse_transform#if:issparse(X)/assign:it {lead}
insert additional entries in indptr:
e.g. if transform changed indptr from [0 2 6 7] to [0 2 3]
col_nonzeros here will be [2 0 1] so indptr becomes [0 2 2 3]

## SelectorMixin.get_feature_names_out {doc}
Mask feature names according to selected features.

        Parameters
        ----------
        input_features : array-like of str or None, default=None
            Input features.

            - If `input_features` is `None`, then `feature_names_in_` is
              used as feature names in. If `feature_names_in_` is not defined,
              then the following input feature names are generated:
              `["x0", "x1", ..., "x(n_features_in_ - 1)"]`.
            - If `input_features` is an array-like, then `input_features` must
              match `feature_names_in_` if `feature_names_in_` is defined.

        Returns
        -------
        feature_names_out : ndarray of str objects
            Transformed feature names.
        

## _get_feature_importances {doc}

    Retrieve and aggregate (ndim > 1)  the feature importances
    from an estimator. Also optionally applies transformation.

    Parameters
    ----------
    estimator : estimator
        A scikit-learn estimator from which we want to get the feature
        importances.

    getter : "auto", str or callable
        An attribute or a callable to get the feature importance. If `"auto"`,
        `estimator` is expected to expose `coef_` or `feature_importances`.

    transform_func : {"norm", "square"}, default=None
        The transform to apply to the feature importances. By default (`None`)
        no transformation is applied.

    norm_order : int, default=1
        The norm order to apply when `transform_func="norm"`. Only applied
        when `importances.ndim > 1`.

    Returns
    -------
    importances : ndarray of shape (n_features,)
        The features importances, optionally transformed.
    

## _get_feature_importances#if:isinstance(getter, str)/if:getter == "auto"/if:isinstance(estimator, _PLS)/assign:getter {lead}
TODO(1.3): remove this branch
