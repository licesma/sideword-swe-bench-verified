---
style: numpy
---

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
Get weight matrix from from distance matrix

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

        Returns
        -------
        self : object
        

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

## KNNImputer.transform#assign:dist {lead}
Pairwise distances between receivers and fitted samples

## KNNImputer.transform#assign:dist_idx_map {lead}
Maps from indices from X to indices in dist matrix

## KNNImputer.transform#assign:valid_idx {lead}
Find and impute missing

## KNNImputer.transform#for:col in range(X.shape[1])/if:len(potential_donors_idx) == 0 {lead}
column was all missing during training

## KNNImputer.transform#for:col in range(X.shape[1])/if:not np.any(mask[:, col]) {lead}
column has no missing values

## KNNImputer.transform#for:col in range(X.shape[1])/assign:dist_subset {lead}
distances for samples that needed imputation for column

## KNNImputer.transform#for:col in range(X.shape[1])/assign:all_nan_dist_mask {lead}
receivers with all nan distances impute with mean

## KNNImputer.transform#for:col in range(X.shape[1])/if:all_nan_receivers_idx.size/if:len(all_nan_receivers_idx) == len(receivers_idx)/continue {lead}
all receivers imputed with mean

## KNNImputer.transform#for:col in range(X.shape[1])/if:all_nan_receivers_idx.size/assign:receivers_idx {lead}
receivers with at least one defined distance
