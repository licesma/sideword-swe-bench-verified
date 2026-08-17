---
style: numpy
---

## <module> {doc}
Automatically download MLdata datasets.

## <module>#import:os {lead}
Copyright (c) 2011 Pietro Berkes
License: BSD 3 clause

## <module>#try/import:urllib2~1 {lead}
Python 2

## <module>#try/except:ImportError/import:urllib.error {lead}
Python 3+

## mldata_filename {doc}
Convert a raw name for a data set in a mldata.org filename.

    Parameters
    ----------
    dataname : str
        Name of dataset

    Returns
    -------
    fname : str
        The converted dataname.
    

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
