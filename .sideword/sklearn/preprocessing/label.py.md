---
style: numpy
---

## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Olivier Grisel <olivier.grisel@ensta.org>
         Andreas Mueller <amueller@ais.uni-bonn.de>
         Joel Nothman <joel.nothman@gmail.com>
         Hamzeh Alsalhi <ha258@cornell.edu>
License: BSD 3 clause

## _encode_numpy#if:uniques is None {lead}
only used in _encode below, see docstring there for details

## _encode_numpy#if:uniques is None/if:encode/else/return {lead}
unique sorts

## _encode_python#if:uniques is None {lead}
only used in _encode below, see docstring there for details

## _encode {doc}
Helper function to factorize (find uniques) and encode values.

    Uses pure python method for object dtype, and numpy method for
    all other dtypes.
    The numpy method has the limitation that the `uniques` need to
    be sorted. Importantly, this is not checked but assumed to already be
    the case. The calling method needs to ensure this for all non-object
    values.

    Parameters
    ----------
    values : array
        Values to factorize or encode.
    uniques : array, optional
        If passed, uniques are not determined from passed values (this
        can be because the user specified categories, or because they
        already have been determined in fit).
    encode : bool, default False
        If True, also encode the values into integer codes based on `uniques`.
    check_unknown : bool, default True
        If True, check for values in ``values`` that are not in ``unique``
        and raise an error. This is ignored for object dtype, and treated as
        True in this case. This parameter is useful for
        _BaseEncoder._transform() to avoid calling _encode_check_unknown()
        twice.

    Returns
    -------
    uniques
        If ``encode=False``. The unique values are sorted if the `uniques`
        parameter was None (and thus inferred from the data).
    (uniques, encoded)
        If ``encode=True``.

    

## _encode_check_unknown {doc}

    Helper function to check for unknowns in values to be encoded.

    Uses pure python method for object dtype, and numpy method for
    all other dtypes.

    Parameters
    ----------
    values : array
        Values to check for unknowns.
    uniques : array
        Allowed uniques values.
    return_mask : bool, default False
        If True, return a mask of the same shape as `values` indicating
        the valid values.

    Returns
    -------
    diff : list
        The unique values present in `values` and not in `uniques` (the
        unknown values).
    valid_mask : boolean array
        Additionally returned if ``return_mask=True``.

    

## LabelEncoder.fit {doc}
Fit label encoder

        Parameters
        ----------
        y : array-like of shape (n_samples,)
            Target values.

        Returns
        -------
        self : returns an instance of self.
        

## LabelEncoder.fit_transform {doc}
Fit label encoder and return encoded labels

        Parameters
        ----------
        y : array-like of shape [n_samples]
            Target values.

        Returns
        -------
        y : array-like of shape [n_samples]
        

## LabelEncoder.transform {doc}
Transform labels to normalized encoding.

        Parameters
        ----------
        y : array-like of shape [n_samples]
            Target values.

        Returns
        -------
        y : array-like of shape [n_samples]
        

## LabelEncoder.transform#if:_num_samples(y) == 0 {lead}
transform of empty array is empty array

## LabelEncoder.inverse_transform {doc}
Transform labels back to original encoding.

        Parameters
        ----------
        y : numpy array of shape [n_samples]
            Target values.

        Returns
        -------
        y : numpy array of shape [n_samples]
        

## LabelEncoder.inverse_transform#if:_num_samples(y) == 0 {lead}
inverse transform of empty array is empty array

## LabelBinarizer.fit {doc}
Fit label binarizer

        Parameters
        ----------
        y : array of shape [n_samples,] or [n_samples, n_classes]
            Target values. The 2-d matrix should only contain 0 and 1,
            represents multilabel classification.

        Returns
        -------
        self : returns an instance of self.
        

## LabelBinarizer.fit_transform {doc}
Fit label binarizer and transform multi-class labels to binary
        labels.

        The output of transform is sometimes referred to as
        the 1-of-K coding scheme.

        Parameters
        ----------
        y : array or sparse matrix of shape [n_samples,] or \
            [n_samples, n_classes]
            Target values. The 2-d matrix should only contain 0 and 1,
            represents multilabel classification. Sparse matrix can be
            CSR, CSC, COO, DOK, or LIL.

        Returns
        -------
        Y : array or CSR matrix of shape [n_samples, n_classes]
            Shape will be [n_samples, 1] for binary problems.
        

## LabelBinarizer.transform {doc}
Transform multi-class labels to binary labels

        The output of transform is sometimes referred to by some authors as
        the 1-of-K coding scheme.

        Parameters
        ----------
        y : array or sparse matrix of shape [n_samples,] or \
            [n_samples, n_classes]
            Target values. The 2-d matrix should only contain 0 and 1,
            represents multilabel classification. Sparse matrix can be
            CSR, CSC, COO, DOK, or LIL.

        Returns
        -------
        Y : numpy array or CSR matrix of shape [n_samples, n_classes]
            Shape will be [n_samples, 1] for binary problems.
        

## LabelBinarizer.inverse_transform {doc}
Transform binary labels back to multi-class labels

        Parameters
        ----------
        Y : numpy array or sparse matrix with shape [n_samples, n_classes]
            Target values. All sparse matrices are converted to CSR before
            inverse transformation.

        threshold : float or None
            Threshold used in the binary and multi-label cases.

            Use 0 when ``Y`` contains the output of decision_function
            (classifier).
            Use 0.5 when ``Y`` contains the output of predict_proba.

            If None, the threshold is assumed to be half way between
            neg_label and pos_label.

        Returns
        -------
        y : numpy array or CSR matrix of shape [n_samples] Target values.

        Notes
        -----
        In the case when the binary labels are fractional
        (probabilistic), inverse_transform chooses the class with the
        greatest value. Typically, this allows to use the output of a
        linear model's decision_function method directly as the input
        of inverse_transform.
        

## label_binarize#if:not isinstance(y, list)/assign:y {lead}
XXX Workaround that will be removed when list of list format is
dropped

## label_binarize#assign:pos_switch {lead}
To account for pos_label == 0 in the dense case

## label_binarize#if:y_type in ("binary", "multiclass")/assign:y_in_classes {lead}
pick out the known labels from y

## label_binarize#if:np.any(classes != sorted_class) {lead}
preserve label ordering

## _inverse_binarize_multiclass {doc}
Inverse label binarization transformation for multiclass.

    Multiclass uses the maximal score instead of a threshold.
    

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:y {lead}
Find the argmax for each row in y where y is a CSR matrix

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:y_i_all_argmax {lead}
picks out all indices obtaining the maximum per row

## _inverse_binarize_multiclass#if:sp.issparse(y)/if:row_max[-1] == 0 {lead}
For corner case where last row has a max of 0

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:index_first_argmax {lead}
Gets the index of the first argmax in each row from y_i_all_argmax

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:y_ind_ext {lead}
first argmax of each row

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:y_i_argmax[np.where(row_nnz == 0)[0]] {lead}
Handle rows of all 0

## _inverse_binarize_multiclass#if:sp.issparse(y)/assign:samples {lead}
Handles rows with max of 0 that contain negative numbers

## _inverse_binarize_thresholding {doc}
Inverse label binarization transformation using thresholding.

## _inverse_binarize_thresholding#if:sp.issparse(y) {lead}
Perform thresholding

## _inverse_binarize_thresholding#if:output_type == "binary" {lead}
Inverse transform data

## MultiLabelBinarizer.fit {doc}
Fit the label sets binarizer, storing :term:`classes_`

        Parameters
        ----------
        y : iterable of iterables
            A set of labels (any orderable and hashable object) for each
            sample. If the `classes` parameter is set, `y` will not be
            iterated.

        Returns
        -------
        self : returns this MultiLabelBinarizer instance
        

## MultiLabelBinarizer.fit_transform {doc}
Fit the label sets binarizer and transform the given label sets

        Parameters
        ----------
        y : iterable of iterables
            A set of labels (any orderable and hashable object) for each
            sample. If the `classes` parameter is set, `y` will not be
            iterated.

        Returns
        -------
        y_indicator : array or CSR matrix, shape (n_samples, n_classes)
            A matrix such that `y_indicator[i, j] = 1` iff `classes_[j]` is in
            `y[i]`, and 0 otherwise.
        

## MultiLabelBinarizer.fit_transform#assign:class_mapping~1 {lead}
Automatically increment on new class

## MultiLabelBinarizer.fit_transform#assign:tmp {lead}
sort classes and reorder columns

## MultiLabelBinarizer.fit_transform#assign:dtype {lead}
(make safe for tuples)

## MultiLabelBinarizer.fit_transform#assign:yt.indices {lead}
ensure yt.indices keeps its current dtype

## MultiLabelBinarizer.transform {doc}
Transform the given label sets

        Parameters
        ----------
        y : iterable of iterables
            A set of labels (any orderable and hashable object) for each
            sample. If the `classes` parameter is set, `y` will not be
            iterated.

        Returns
        -------
        y_indicator : array or CSR matrix, shape (n_samples, n_classes)
            A matrix such that `y_indicator[i, j] = 1` iff `classes_[j]` is in
            `y[i]`, and 0 otherwise.
        

## MultiLabelBinarizer._transform {doc}
Transforms the label sets with a given mapping

        Parameters
        ----------
        y : iterable of iterables
        class_mapping : Mapping
            Maps from label to column index in label indicator matrix

        Returns
        -------
        y_indicator : sparse CSR matrix, shape (n_samples, n_classes)
            Label indicator matrix
        

## MultiLabelBinarizer.inverse_transform {doc}
Transform the given indicator matrix into label sets

        Parameters
        ----------
        yt : array or sparse matrix of shape (n_samples, n_classes)
            A matrix containing only 1s ands 0s.

        Returns
        -------
        y : list of tuples
            The set of labels for each sample such that `y[i]` consists of
            `classes_[j]` for each `yt[i, j] == 1`.
        
