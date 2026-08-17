---
style: numpy
---

## <module> {doc}
Automatically download MLdata datasets.

## <module>#import:os {lead}
Copyright (c) 2011 Pietro Berkes
License: BSD 3 clause

## mldata_filename {doc}
Convert a raw name for a data set in a mldata.org filename.

    .. deprecated:: 0.20
        Will be removed in version 0.22

    Parameters
    ----------
    dataname : str
        Name of dataset

    Returns
    -------
    fname : str
        The converted dataname.
    

## fetch_mldata {doc}
Fetch an mldata.org data set

    mldata.org is no longer operational.

    If the file does not exist yet, it is downloaded from mldata.org .

    mldata.org does not have an enforced convention for storing data or
    naming the columns in a data set. The default behavior of this function
    works well with the most common cases:

      1) data values are stored in the column 'data', and target values in the
         column 'label'
      2) alternatively, the first column stores target values, and the second
         data values
      3) the data array is stored as `n_features x n_samples` , and thus needs
         to be transposed to match the `sklearn` standard

    Keyword arguments allow to adapt these defaults to specific data sets
    (see parameters `target_name`, `data_name`, `transpose_data`, and
    the examples below).

    mldata.org data sets may have multiple columns, which are stored in the
    Bunch object with their original name.

    .. deprecated:: 0.20
        Will be removed in version 0.22

    Parameters
    ----------

    dataname : str
        Name of the data set on mldata.org,
        e.g.: "leukemia", "Whistler Daily Snowfall", etc.
        The raw name is automatically converted to a mldata.org URL .

    target_name : optional, default: 'label'
        Name or index of the column containing the target values.

    data_name : optional, default: 'data'
        Name or index of the column containing the data.

    transpose_data : optional, default: True
        If True, transpose the downloaded data array.

    data_home : optional, default: None
        Specify another download and cache folder for the data sets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    Returns
    -------

    data : Bunch
        Dictionary-like object, the interesting attributes are:
        'data', the data to learn, 'target', the classification labels,
        'DESCR', the full description of the dataset, and
        'COL_NAMES', the original names of the dataset columns.
    

## fetch_mldata#assign:dataname {lead}
normalize dataset name

## fetch_mldata#assign:data_home~1 {lead}
check if this data set has been already downloaded

## fetch_mldata#if:not exists(filename) {lead}
if the file does not exist, download it

## fetch_mldata#if:not exists(filename)/try~2 {lead}
store Matlab file

## fetch_mldata#with:open(filename, 'rb') {lead}
load dataset matlab file

## fetch_mldata#assign:col_names {lead~1}
-- extract data from matlab_dict

## fetch_mldata#assign:col_names {lead~2}
flatten column names

## fetch_mldata#if:isinstance(target_name, numbers.Integral) {lead}
if target or data names are indices, transform then into names

## fetch_mldata#assign:dataset {lead}
rules for making sense of the mldata.org data format
(earlier ones have priority):
1) there is only one array => it is "data"
2) there are multiple arrays
   a) copy all columns in the bunch, using their column name
   b) if there is a column called `target_name`, set "target" to it,
       otherwise set "target" to first column
   c) if there is a column called `data_name`, set "data" to it,
       otherwise set "data" to second column

## fetch_mldata#if:len(col_names) == 1 {lead}
1) there is only one array => it is considered data

## fetch_mldata#if:len(col_names) == 1/else {lead}
2) there are multiple arrays

## fetch_mldata#if:transpose_data {lead}
set axes to scikit-learn conventions

## setup_module {lead}
The following is used by test runners to setup the docstring tests fixture

## setup_module#import:sklearn.utils.testing {lead}
setup mock urllib2 module to avoid downloading from mldata.org
