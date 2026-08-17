---
style: numpy
---

## _check_feature_names {doc}
Check feature names.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input data.

    feature_names : None or array-like of shape (n_names,), dtype=str
        Feature names to check or `None`.

    Returns
    -------
    feature_names : list of str
        Feature names validated. If `feature_names` is `None`, then a list of
        feature names is provided, i.e. the column names of a pandas dataframe
        or a generic list of feature names (e.g. `["x0", "x1", ...]`) for a
        NumPy array.
    

## _check_feature_names#if:feature_names is None/if:hasattr(X, "columns") and hasattr(X.columns, "tolist")/assign:feature_names {lead}
get the column names for a pandas dataframe

## _check_feature_names#if:feature_names is None/if:hasattr(X, "columns") and hasattr(X.columns, "tolist")/else/assign:feature_names {lead}
define a list of numbered indices for a numpy array

## _check_feature_names#if:feature_names is None/elif:hasattr(feature_names, "tolist")/assign:feature_names {lead}
convert numpy array or pandas index to a list

## _get_feature_index {doc}
Get feature index.

    Parameters
    ----------
    fx : int or str
        Feature index or name.

    feature_names : list of str, default=None
        All feature names from which to search the indices.

    Returns
    -------
    idx : int
        Feature index.
    
