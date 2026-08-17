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
          and cannot be used, eg for the `categories_` attribute.

        

## _BaseEncoder._check_X#if:not (hasattr(X, 'iloc') and getattr(X, 'ndim', 0) == 2)/assign:X_temp {lead}
if not a dataframe, do normal check_array validation

## _BaseEncoder._check_X#if:not (hasattr(X, 'iloc') and getattr(X, 'ndim', 0) == 2)/else/assign:needs_validation {lead}
pandas dataframe, do validation later column by column, in order
to keep the dtype information to be used in the encoder.

## _BaseEncoder._get_feature#if:hasattr(X, 'iloc')/return {lead}
pandas dataframes

## _BaseEncoder._get_feature#return {lead}
numpy arrays, sparse arrays

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == 'error'/else/assign:X_mask[:, i] {lead}
Set the problematic rows to an acceptable value and
continue `The rows are marked `X_mask` and will be
removed later.

## _BaseEncoder._transform#for:i in range(n_features)/if:not np.all(valid_mask)/if:handle_unknown == 'error'/else/if:self.categories_[i].dtype.kind in ('U', 'S') and self.categories_[i].itemsize > Xi.itemsize {lead}
cast Xi into the largest string type necessary
to handle different lengths of numpy strings

## _BaseEncoder._transform#for:i in range(n_features)/assign:_, encoded {lead}
We use check_unknown=False, since _encode_check_unknown was
already called above.

## OneHotEncoder._validate_keywords#if:self.drop is not None and self.handle_unknown != 'error' {lead}
If we have both dropped columns and ignored unknown
values, there will be ambiguous cells. This creates difficulties
in interpreting the model.

## OneHotEncoder.fit {doc}
Fit OneHotEncoder to X.

        Parameters
        ----------
        X : array-like, shape [n_samples, n_features]
            The data to determine the categories of each feature.

        Returns
        -------
        self
        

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
        

## OneHotEncoder.transform#assign:X_int, X_mask {lead}
validation of X happens in _check_X called by _transform

## OneHotEncoder.transform#if:self.drop is not None/assign:keep_cells {lead}
We remove all the dropped categories from mask, and decrement all
categories that occur after them to avoid an empty column.

## OneHotEncoder.inverse_transform {doc}
Convert the back data to the original representation.

        In case unknown categories are encountered (all zeros in the
        one-hot encoding), ``None`` is used to represent this category.

        Parameters
        ----------
        X : array-like or sparse matrix, shape [n_samples, n_encoded_features]
            The transformed data.

        Returns
        -------
        X_tr : array-like, shape [n_samples, n_features]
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

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == 'ignore'/if:unknown.any() {lead}
ignored unknown categories: we have a row of all zero

## OneHotEncoder.inverse_transform#for:i in range(n_features)/if:self.handle_unknown == 'ignore'/elif:self.drop is not None {lead}
drop will either be None or handle_unknown will be error. If
self.drop is not None, then we can safely assume that all of
the nulls in each column are the dropped value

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
