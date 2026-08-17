---
style: numpy
---

## <module> {lead}
Authors: Ashim Bhattarai <ashimb9@gmail.com>
         Thomas J Fan <thomasjpfan@gmail.com>
License: BSD 3 clause

## KNNImputer._calc_impute {doc}
Helper function to impute a single column.

        Parameters
        ----------
        dist_pot_donors : ndarray of shape (n_receivers, n_potential_donors)
            Distance matrix between the receivers and potential donors from
            training set. There must be at least one non-nan distance between
            a receiver and a potential donor.

        n_neighbors : int
            Number of neighbors to consider.

        fit_X_col : ndarray of shape (n_potential_donors,)
            Column of potential donors from training set.

        mask_fit_X_col : ndarray of shape (n_potential_donors,)
            Missing mask for fit_X_col.

        Returns
        -------
        imputed_values: ndarray of shape (n_receivers,)
            Imputed values for receiver.
        

## KNNImputer._calc_impute#assign:donors_idx {lead}
Get donors

## KNNImputer._calc_impute#assign:donors_dist {lead}
Get weight matrix from distance matrix

## KNNImputer._calc_impute#if:weight_matrix is not None {lead}
fill nans with zeros

## KNNImputer._calc_impute#assign:donors~1 {lead}
Retrieve donor values and calculate kNN average

## KNNImputer.fit {doc}
Fit the imputer on X.

        Parameters
        ----------
        X : array-like shape of (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self : object
            The fitted `KNNImputer` class instance.
        

## KNNImputer.fit#if:not is_scalar_nan(self.missing_values) {lead}
Check data integrity and calling arguments

## KNNImputer.transform {doc}
Impute all missing values in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input data to complete.

        Returns
        -------
        X : array-like of shape (n_samples, n_output_features)
            The imputed dataset. `n_output_features` is the number of features
            that is not always missing during `fit`.
        

## KNNImputer.transform#if:not np.any(mask) {lead}
Removes columns where the training data is all nan

## KNNImputer.transform#if:not np.any(mask)/if:self.keep_empty_features {lead}
No missing values in X

## KNNImputer.transform#assign:dist_idx_map {lead}
Maps from indices from X to indices in dist matrix

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1]) {lead}
Find and impute missing by column

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/if:not valid_mask[col]/continue {lead}
column was all missing during training

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/if:not np.any(col_mask)/continue {lead}
column has no missing values

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/assign:receivers_idx {lead}
receivers_idx are indices in X

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/assign:dist_subset {lead}
distances for samples that needed imputation for column

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/assign:all_nan_dist_mask {lead}
receivers with all nan distances impute with mean

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/if:all_nan_receivers_idx.size/if:len(all_nan_receivers_idx) == len(receivers_idx)/continue {lead}
all receivers imputed with mean

## KNNImputer.transform.process_chunk#for:col in range(X.shape[1])/if:all_nan_receivers_idx.size/assign:receivers_idx {lead}
receivers with at least one defined distance

## KNNImputer.transform#assign:gen {lead}
process in fixed-memory chunks

## KNNImputer.transform#for:chunk in gen/pass {lead}
process_chunk modifies X in place. No return value.

## KNNImputer.get_feature_names_out {doc}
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
        
