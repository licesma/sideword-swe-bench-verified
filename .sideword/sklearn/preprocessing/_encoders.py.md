---
style: numpy
---

## <module> {lead}
Authors: Andreas Mueller <amueller@ais.uni-bonn.de>
         Joris Van den Bossche <jorisvandenbossche@gmail.com>
License: BSD 3 clause

## _BaseEncoder {doc}

    Base class for encoders that includes the code to categorize and
    transform the input features.

    

## _BaseEncoder._check_X {doc}

        Perform custom check_array:
        - convert list of strings to object dtype
        - check for missing values for object dtype data (check_array does
          not do that)
        - return list of features (arrays): this list of features is
          constructed feature by feature to preserve the data types
          of pandas DataFrame columns, as otherwise information is lost
          and cannot be used, e.g. for the `categories_` attribute.

        

## _BaseEncoder._check_X#if:not (hasattr(X, "iloc") and getattr(X, "ndim", 0) == 2)/assign:X_temp {lead}
if not a dataframe, do normal check_array validation

## _BaseEncoder._check_X#if:not (hasattr(X, "iloc") and getattr(X, "ndim", 0) == 2)/else/assign:needs_validation {lead}
pandas dataframe, do validation later column by column, in order
to keep the dtype information to be used in the encoder.

## _BaseEncoder._fit#for:i in range(n_features)/if:self.categories == "auto"/else/if:np.issubdtype(Xi.dtype, np.str_)/assign:Xi_dtype {lead}
Always convert string categories to objects to avoid
unexpected string truncation for longer category labels
passed in the constructor.

## _BaseEncoder._fit#for:i in range(n_features)/if:self.categories == "auto"/else/if:Xi.dtype.kind not in "OUS"/assign:stop_idx {lead}
if there are nans, nan should be the last element

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == "error"/else/assign:X_mask[:, i] {lead}
Set the problematic rows to an acceptable value and
continue `The rows are marked `X_mask` and will be
removed later.

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == "error"/else/if:self.categories_[i].dtype.kind in ("U", "S") and self.categories_[i].itemsize > Xi.itemsize {lead}
cast Xi into the largest string type necessary
to handle different lengths of numpy strings

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == "error"/else/if:self.categories_[i].dtype.kind in ("U", "S") and self.categories_[i].itemsize > Xi.itemsize/elif:self.categories_[i].dtype.kind == "O" and Xi.dtype.kind == "U"/assign:Xi {lead}
categories are objects and Xi are numpy strings.
Cast Xi to an object dtype to prevent truncation
when setting invalid values.

## _BaseEncoder._transform#for:i in range(n_features)/assign:X_int[:, i] {lead}
We use check_unknown=False, since _check_unknown was
already called above.

## OneHotEncoder._parameter_constraints#key:dtype {trail}
validation delegated to numpy

## OneHotEncoder._parameter_constraints#key:sparse/item:Hidden(StrOptions({"deprecated"}))/arg:StrOptions({"deprecated"})/arg:{"deprecated"}/item:"deprecated" {trail}
deprecated

## OneHotEncoder.sparse {lead}
TODO(1.4): Remove self.sparse

## OneHotEncoder.infrequent_categories_ {doc}
Infrequent categories for each feature.

## OneHotEncoder.infrequent_categories_#assign:infrequent_indices {lead}
raises an AttributeError if `_infrequent_indices` is not defined

## OneHotEncoder._check_infrequent_enabled {doc}

        This functions checks whether _infrequent_enabled is True or False.
        This has to be called after parameter validation in the fit function.
        

## OneHotEncoder._map_drop_idx_to_infrequent {doc}
Convert `drop_idx` into the index for infrequent categories.

        If there are no infrequent categories, then `drop_idx` is
        returned. This method is called in `_compute_drop_idx` when the `drop`
        parameter is an array-like.
        

## OneHotEncoder._map_drop_idx_to_infrequent#assign:infrequent_indices {lead}
Raise error when explicitly dropping a category that is infrequent

## OneHotEncoder._compute_drop_idx {doc}
Compute the drop indices associated with `self.categories_`.

        If `self.drop` is:
        - `None`, returns `None`.
        - `'first'`, returns all zeros to drop the first category.
        - `'if_binary'`, returns zero if the category is binary and `None`
          otherwise.
        - array-like, returns the indices of the categories that match the
          categories in `self.drop`. If the dropped category is an infrequent
          category, then the index for the infrequent category is used. This
          means that the entire infrequent category is dropped.
        

## OneHotEncoder._compute_drop_idx#if:self.drop is None/else/for:feature_idx, (drop_val, cat_list) in enumerate( zip(drop_array, self.categories_) )/if:not is_scalar_nan(drop_val)/if:drop_idx.size {trail}
found drop idx

## OneHotEncoder._compute_drop_idx#if:self.drop is None/else/for:feature_idx, (drop_val, cat_list) in enumerate( zip(drop_array, self.categories_) )/for:cat_idx, cat in enumerate(cat_list) {lead}
drop_val is nan, find nan in categories manually

## OneHotEncoder._compute_drop_idx#if:self.drop is None/else/for:feature_idx, (drop_val, cat_list) in enumerate( zip(drop_array, self.categories_) )/for:cat_idx, cat in enumerate(cat_list)/else {trail}
loop did not break thus drop is missing

## OneHotEncoder._identify_infrequent {doc}
Compute the infrequent indices.

        Parameters
        ----------
        category_count : ndarray of shape (n_cardinality,)
            Category counts.

        n_samples : int
            Number of samples.

        col_idx : int
            Index of the current category. Only used for the error message.

        Returns
        -------
        output : ndarray of shape (n_infrequent_categories,) or None
            If there are infrequent categories, indices of infrequent
            categories. Otherwise None.
        

## OneHotEncoder._identify_infrequent#if:self.max_categories is not None and self.max_categories < n_current_features/assign:smallest_levels {lead}
stable sort to preserve original count order

## OneHotEncoder._fit_infrequent_category_mapping {doc}
Fit infrequent categories.

        Defines the private attribute: `_default_to_infrequent_mappings`. For
        feature `i`, `_default_to_infrequent_mappings[i]` defines the mapping
        from the integer encoding returned by `super().transform()` into
        infrequent categories. If `_default_to_infrequent_mappings[i]` is None,
        there were no infrequent categories in the training set.

        For example if categories 0, 2 and 4 were frequent, while categories
        1, 3, 5 were infrequent for feature 7, then these categories are mapped
        to a single output:
        `_default_to_infrequent_mappings[7] = array([0, 3, 1, 3, 2, 3])`

        Defines private attribute: `_infrequent_indices`. `_infrequent_indices[i]`
        is an array of indices such that
        `categories_[i][_infrequent_indices[i]]` are all the infrequent category
        labels. If the feature `i` has no infrequent categories
        `_infrequent_indices[i]` is None.

        .. versionadded:: 1.1

        Parameters
        ----------
        n_samples : int
            Number of samples in training set.
        category_counts: list of ndarray
            `category_counts[i]` is the category counts corresponding to
            `self.categories_[i]`.
        

## OneHotEncoder._default_to_infrequent_mappings {lead}
compute mapping from default mapping to infrequent mapping

## OneHotEncoder._fit_infrequent_category_mapping#for:cats, infreq_idx in zip(self.categories_, self._infrequent_indices)/if:infreq_idx is None {lead}
no infrequent categories

## OneHotEncoder._fit_infrequent_category_mapping#for:cats, infreq_idx in zip(self.categories_, self._infrequent_indices)/assign:mapping {lead}
infrequent indices exist

## OneHotEncoder._fit_infrequent_category_mapping#for:cats, infreq_idx in zip(self.categories_, self._infrequent_indices)/assign:n_frequent_cats {lead}
infrequent categories are mapped to the last element.

## OneHotEncoder._map_infrequent_categories {doc}
Map infrequent categories to integer representing the infrequent category.

        This modifies X_int in-place. Values that were invalid based on `X_mask`
        are mapped to the infrequent category if there was an infrequent
        category for that feature.

        Parameters
        ----------
        X_int: ndarray of shape (n_samples, n_features)
            Integer encoded categories.

        X_mask: ndarray of shape (n_samples, n_features)
            Bool mask for valid values in `X_int`.
        

## OneHotEncoder._map_infrequent_categories#for:col_idx in range(X_int.shape[1])/if:self.handle_unknown == "infrequent_if_exist"/assign:X_mask[:, col_idx] {lead}
All the unknown values are now mapped to the
infrequent_idx[0], which makes the unknown values valid
This is needed in `transform` when the encoding is formed
using `X_mask`.

## OneHotEncoder._map_infrequent_categories#for:i, mapping in enumerate(self._default_to_infrequent_mappings) {lead}
Remaps encoding in `X_int` where the infrequent categories are
grouped together.

## OneHotEncoder._compute_transformed_categories {doc}
Compute the transformed categories used for column `i`.

        1. If there are infrequent categories, the category is named
        'infrequent_sklearn'.
        2. Dropped columns are removed when remove_dropped=True.
        

## OneHotEncoder._compute_transformed_categories#if:self._infrequent_enabled/if:infreq_map is not None/assign:cats {lead}
infrequent category is always at the end

## OneHotEncoder._remove_dropped_categories {doc}
Remove dropped categories.

## OneHotEncoder._compute_n_features_outs {doc}
Compute the n_features_out for each input feature.

## OneHotEncoder._compute_n_features_outs#for:i, infreq_idx in enumerate(self._infrequent_indices) {lead}
infrequent is enabled, the number of features out are reduced
because the infrequent categories are grouped together

## OneHotEncoder.fit {doc}

        Fit OneHotEncoder to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to determine the categories of each feature.

        y : None
            Ignored. This parameter exists only for compatibility with
            :class:`~sklearn.pipeline.Pipeline`.

        Returns
        -------
        self
            Fitted encoder.
        

## OneHotEncoder.transform {doc}

        Transform X using one-hot encoding.

        If there are infrequent categories for a feature, the infrequent
        categories will be grouped into a single category.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to encode.

        Returns
        -------
        X_out : {ndarray, sparse matrix} of shape \
                (n_samples, n_encoded_features)
            Transformed input. If `sparse_output=True`, a sparse matrix will be
            returned.
        

## OneHotEncoder.transform#assign:warn_on_unknown {lead}
validation of X happens in _check_X called by _transform

## OneHotEncoder.transform#if:self.drop_idx_ is not None/assign:keep_cells {lead}
We remove all the dropped categories from mask, and decrement all
categories that occur after them to avoid an empty column.

## OneHotEncoder.transform#if:self.drop_idx_ is not None/for:i, cats in enumerate(self.categories_)/if:to_drop[i] is None {lead}
drop='if_binary' but feature isn't binary

## OneHotEncoder.transform#if:self.drop_idx_ is not None/for:i, cats in enumerate(self.categories_)/if:to_drop[i] is None/assign:to_drop[i] {lead}
set to cardinality to not drop from X_int

## OneHotEncoder.inverse_transform {doc}

        Convert the data back to the original representation.

        When unknown categories are encountered (all zeros in the
        one-hot encoding), ``None`` is used to represent this category. If the
        feature with the unknown category has a dropped category, the dropped
        category will be its inverse.

        For a given input feature, if there is an infrequent category,
        'infrequent_sklearn' will be used to represent the infrequent category.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape \
                (n_samples, n_encoded_features)
            The transformed data.

        Returns
        -------
        X_tr : ndarray of shape (n_samples, n_features)
            Inverse transformed array.
        

## OneHotEncoder.inverse_transform#assign:msg {lead}
validate shape of passed X

## OneHotEncoder.inverse_transform#assign:dt {lead}
create resulting array of appropriate dtype

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:n_categories == 0 {lead}
Only happens if there was a column with a unique
category. In this case we just fill the column with this
unique category value.

## OneHotEncoder.inverse_transform#for:i in range(n_features)/assign:labels {lead}
for sparse X argmax returns 2D matrix, ensure 1D array

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == "ignore" or ( self.handle_unknown == "infrequent_if_exist" and infrequent_indices[i] is None )/if:unknown.any() {lead}
ignored unknown categories: we have a row of all zero

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == "ignore" or ( self.handle_unknown == "infrequent_if_exist" and infrequent_indices[i] is None )/if:unknown.any()/if:self.drop_idx_ is None or self.drop_idx_[i] is None {lead}
if categories were dropped then unknown categories will
be mapped to the dropped category

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == "ignore" or ( self.handle_unknown == "infrequent_if_exist" and infrequent_indices[i] is None )/else/if:dropped.any()/assign:drop_idx {lead}
we can safely assume that all of the nulls in each column
are the dropped value

## OneHotEncoder.inverse_transform#if:found_unknown {lead}
if ignored are found: potentially need to upcast result to
insert None values

## OneHotEncoder.get_feature_names_out {doc}
Get output feature names for transformation.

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
        

## OneHotEncoder._check_get_feature_name_combiner#if:self.feature_name_combiner == "concat"/else {trail}
callable

## OrdinalEncoder._parameter_constraints#key:dtype {trail}
validation delegated to numpy

## OrdinalEncoder.fit {doc}

        Fit the OrdinalEncoder to X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to determine the categories of each feature.

        y : None
            Ignored. This parameter exists only for compatibility with
            :class:`~sklearn.pipeline.Pipeline`.

        Returns
        -------
        self : object
            Fitted encoder.
        

## OrdinalEncoder.fit#call:self._fit {lead}
`_fit` will only raise an error when `self.handle_unknown="error"`

## OrdinalEncoder._missing_indices {lead}
stores the missing indices per category

## OrdinalEncoder.fit#if:self._missing_indices/if:not is_scalar_nan(self.encoded_missing_value)/assign:invalid_features {lead}
Features are invalid when they contain a missing category
and encoded_missing_value was already used to encode a
known category

## OrdinalEncoder.fit#if:self._missing_indices/if:not is_scalar_nan(self.encoded_missing_value)/if:invalid_features/if:hasattr(self, "feature_names_in_") {lead}
Use feature names if they are avaliable

## OrdinalEncoder.transform {doc}

        Transform X to ordinal codes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data to encode.

        Returns
        -------
        X_out : ndarray of shape (n_samples, n_features)
            Transformed input.
        

## OrdinalEncoder.transform#if:self.handle_unknown == "use_encoded_value" {lead}
create separate category for unknown values

## OrdinalEncoder.inverse_transform {doc}

        Convert the data back to the original representation.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_encoded_features)
            The transformed data.

        Returns
        -------
        X_tr : ndarray of shape (n_samples, n_features)
            Inverse transformed array.
        

## OrdinalEncoder.inverse_transform#assign:msg {lead}
validate shape of passed X

## OrdinalEncoder.inverse_transform#assign:dt {lead}
create resulting array of appropriate dtype

## OrdinalEncoder.inverse_transform#for:i in range(n_features)/if:i in self._missing_indices {lead}
replace values of X[:, i] that were nan with actual indices

## OrdinalEncoder.inverse_transform#if:found_unknown {lead}
insert None values for unknown values
