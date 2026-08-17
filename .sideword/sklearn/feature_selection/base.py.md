---
style: numpy
---

## <module> {doc}
Generic feature selection mixin

## <module>#import:abc {lead}
Authors: G. Varoquaux, A. Gramfort, L. Buitinck, J. Nothman
License: BSD 3 clause

## SelectorMixin {doc}

    Transformer mixin that performs feature selection given a support mask

    This mixin provides a feature selector implementation with `transform` and
    `inverse_transform` functionality given an implementation of
    `_get_support_mask`.
    

## SelectorMixin.get_support {doc}

        Get a mask, or integer index, of the features selected

        Parameters
        ----------
        indices : boolean (default False)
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
        

## SelectorMixin.inverse_transform {doc}

        Reverse the transformation operation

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
