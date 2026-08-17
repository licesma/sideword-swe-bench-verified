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

        

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == 'error'/else/assign:X_mask[:, i] {lead}
Set the problematic rows to an acceptable value and
continue `The rows are marked `X_mask` and will be
removed later.

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == 'error'/else/if:self.categories_[i].dtype.kind in ('U', 'S') and self.categories_[i].itemsize > Xi.itemsize {lead}
cast Xi into the largest string type necessary
to handle different lengths of numpy strings

## OneHotEncoder.active_features_#decorator:property {lead}
Deprecated attributes

## OneHotEncoder._n_values {lead}
internal version of the attributes to handle deprecations

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None {lead}
user manually set the categories or second fit -> never legacy mode

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/elif:self.n_values is not None and self.n_values != 'auto' {lead}
categories not set -> infer if we need legacy mode or not

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/else {trail}
n_values = 'auto'

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/else/assign:self._n_values {lead}
n_values can also be None (default to catch usage), so set
_n_values to 'auto' explicitly

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/else/if:self.handle_unknown == 'ignore'/assign:self._legacy_mode {lead}
no change in behaviour, no need to raise deprecation warning

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/else/if:self.handle_unknown == 'ignore'/if:self.n_values == 'auto'/assign:msg {lead}
user manually specified this

## OneHotEncoder._handle_deprecations#if:self.categories is not None or self._categories is not None/else/if:self.handle_unknown == 'ignore'/else/try {lead}
check if we have integer or categorical input

## OneHotEncoder._handle_deprecations#if:self.categorical_features is not None {lead}
if user specified categorical_features -> always use legacy mode

## OneHotEncoder._handle_deprecations#if:self.categorical_features is not None/if:isinstance(self.categorical_features, str) and self.categorical_features == 'all'/else/assign:n_features {lead}
Set categories_ to empty list if no categorical columns exist

## OneHotEncoder.fit {doc}
Fit OneHotEncoder to X.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to determine the categories of each feature.

        Returns
        -------
        self
        

## OneHotEncoder._legacy_fit_transform {doc}
Assumes X contains only categorical features.

## OneHotEncoder.fit_transform {doc}
Fit OneHotEncoder to X, then transform X.

        Equivalent to fit(X).transform(X) but more convenient.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to encode.

        Returns
        -------
        X_out : sparse matrix if sparse=True else a 2-d array
            Transformed input.
        

## OneHotEncoder._legacy_transform {doc}
Assumes X contains only categorical features.

## OneHotEncoder._legacy_transform#assign:mask {lead}
We use only those categorical features of X that are known using fit.
i.e lesser than n_values_ using mask.
This means, if self.handle_unknown is "ignore", the row_indices and
col_indices corresponding to the unknown categorical feature are
ignored.

## OneHotEncoder._transform_new {doc}
New implementation assuming categorical input

## OneHotEncoder.transform {doc}
Transform X using one-hot encoding.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to encode.

        Returns
        -------
        X_out : sparse matrix if sparse=True else a 2-d array
            Transformed input.
        

## OneHotEncoder.inverse_transform {doc}
Convert the back data to the original representation.

        In case unknown categories are encountered (all zero's in the
        one-hot encoding), ``None`` is used to represent this category.

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_encoded_features]
            The transformed data.

        Returns
        -------
        X_tr : array-like, shape [n_samples, n_features]
            Inverse transformed array.

        

## OneHotEncoder.inverse_transform#param:self {post}
if self._legacy_mode:
    raise ValueError("only supported for categorical features")

## OneHotEncoder.inverse_transform#assign:msg {lead}
validate shape of passed X

## OneHotEncoder.inverse_transform#assign:dt {lead}
create resulting array of appropriate dtype

## OneHotEncoder.inverse_transform#for:i in range(n_features)/assign:labels {lead}
for sparse X argmax returns 2D matrix, ensure 1D array

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == 'ignore'/assign:unknown {lead}
ignored unknown categories: we have a row of all zero's

## OneHotEncoder.inverse_transform#if:found_unknown {lead}
if ignored are found: potentially need to upcast result to
insert None values

## OneHotEncoder.get_feature_names {doc}
Return feature names for output features.

        Parameters
        ----------
        input_features : list of string, length n_features, optional
            String names for input features if available. By default,
            "x0", "x1", ... "xn_features" is used.

        Returns
        -------
        output_feature_names : array of string, length n_output_features

        

## OrdinalEncoder.fit {doc}
Fit the OrdinalEncoder to X.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to determine the categories of each feature.

        Returns
        -------
        self

        

## OrdinalEncoder._categories {lead}
base classes uses _categories to deal with deprecations in
OneHoteEncoder: can be removed once deprecations are removed

## OrdinalEncoder.transform {doc}
Transform X to ordinal codes.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to encode.

        Returns
        -------
        X_out : sparse matrix or a 2-d array
            Transformed input.

        

## OrdinalEncoder.inverse_transform {doc}
Convert the data back to the original representation.

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_encoded_features]
            The transformed data.

        Returns
        -------
        X_tr : array-like, shape [n_samples, n_features]
            Inverse transformed array.

        

## OrdinalEncoder.inverse_transform#assign:msg {lead}
validate shape of passed X

## OrdinalEncoder.inverse_transform#assign:dt {lead}
create resulting array of appropriate dtype
