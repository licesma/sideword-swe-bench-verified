---
style: numpy
---

## <module> {doc}
California housing dataset.

The original database is available from StatLib

    http://lib.stat.cmu.edu/datasets/

The data contains 20,640 observations on 9 variables.

This dataset contains the average house value as target variable
and the following input variables (features): average income,
housing average age, average rooms, average bedrooms, population,
average occupation, latitude, and longitude in that order.

References
----------

Pace, R. Kelley and Ronald Barry, Sparse Spatial Autoregressions,
Statistics and Probability Letters, 33 (1997) 291-297.



## <module> {lead}
Authors: Peter Prettenhofer
License: BSD 3 clause

## ARCHIVE {lead}
The original data can be found at:
https://www.dcc.fc.up.pt/~ltorgo/Regression/cal_housing.tgz

## fetch_california_housing {doc}
Load the California housing dataset (regression).

    ==============   ==============
    Samples total             20640
    Dimensionality                8
    Features                   real
    Target           real 0.15 - 5.
    ==============   ==============

    Read more in the :ref:`User Guide <california_housing_dataset>`.

    Parameters
    ----------
    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    download_if_missing : optional, default=True
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.


    return_X_y : boolean, default=False.
        If True, returns ``(data.data, data.target)`` instead of a Bunch
        object.

        .. versionadded:: 0.20

    Returns
    -------
    dataset : dict-like object with the following attributes:

    dataset.data : ndarray, shape [20640, 8]
        Each row corresponding to the 8 feature values in order.

    dataset.target : numpy array of shape (20640,)
        Each value corresponds to the average house value in units of 100,000.

    dataset.feature_names : array of length 8
        Array of ordered feature names used in the dataset.

    dataset.DESCR : string
        Description of the California housing dataset.

    (data, target) : tuple if ``return_X_y`` is True

        .. versionadded:: 0.20

    Notes
    -----

    This dataset consists of 20,640 samples and 9 features.
    

## fetch_california_housing#if:not exists(filepath)/with:tarfile.open(mode="r:gz", name=archive_path)/assign:columns_index {lead}
Columns are not in the same order compared to the previous
URL resource on lib.stat.cmu.edu

## fetch_california_housing#if:not exists(filepath)/else/assign:cal_housing/arg:[filepath]/item:filepath {post}
TODO: Revert to the following line in v0.23
cal_housing = joblib.load(filepath)

## fetch_california_housing#assign:data[:, 2] {lead}
avg rooms = total rooms / households

## fetch_california_housing#assign:data[:, 3] {lead}
avg bed rooms = total bed rooms / households

## fetch_california_housing#assign:data[:, 5] {lead}
avg occupancy = population / households

## fetch_california_housing#assign:target {lead}
target in units of 100,000
