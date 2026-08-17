---
style: numpy
---

## <module> {doc}
Implementation of ARFF parsers: via LIAC-ARFF and pandas.

## _split_sparse_columns {doc}
Obtains several columns from sparse ARFF representation. Additionally,
    the column indices are re-labelled, given the columns that are not
    included. (e.g., when including [1, 2, 3], the columns will be relabelled
    to [0, 1, 2]).

    Parameters
    ----------
    arff_data : tuple
        A tuple of three lists of equal size; first list indicating the value,
        second the x coordinate and the third the y coordinate.

    include_columns : list
        A list of columns to include.

    Returns
    -------
    arff_data_new : tuple
        Subset of arff data with only the include columns indicated by the
        include_columns argument.
    

## _sparse_data_to_array#assign:num_obs {lead}
turns the sparse data back into an array (can't use toarray() function,
as this does only work on numeric data)

## _sparse_data_to_array#assign:y {lead}
TODO: improve for efficiency

## _post_process_frame {doc}
Post process a dataframe to select the desired columns in `X` and `y`.

    Parameters
    ----------
    frame : dataframe
        The dataframe to split into `X` and `y`.

    feature_names : list of str
        The list of feature names to populate `X`.

    target_names : list of str
        The list of target names to populate `y`.

    Returns
    -------
    X : dataframe
        The dataframe containing the features.

    y : {series, dataframe} or None
        The series or dataframe containing the target.
    

## _liac_arff_parser {doc}
ARFF parser using the LIAC-ARFF library coded purely in Python.

    This parser is quite slow but consumes a generator. Currently it is needed
    to parse sparse datasets. For dense datasets, it is recommended to instead
    use the pandas-based parser, although it does not always handles the
    dtypes exactly the same.

    Parameters
    ----------
    gzip_file : GzipFile instance
        The file compressed to be read.

    output_arrays_type : {"numpy", "sparse", "pandas"}
        The type of the arrays that will be returned. The possibilities ara:

        - `"numpy"`: both `X` and `y` will be NumPy arrays;
        - `"sparse"`: `X` will be sparse matrix and `y` will be a NumPy array;
        - `"pandas"`: `X` will be a pandas DataFrame and `y` will be either a
          pandas Series or DataFrame.

    columns_info : dict
        The information provided by OpenML regarding the columns of the ARFF
        file.

    feature_names_to_select : list of str
        A list of the feature names to be selected.

    target_names_to_select : list of str
        A list of the target names to be selected.

    Returns
    -------
    X : {ndarray, sparse matrix, dataframe}
        The data matrix.

    y : {ndarray, dataframe, series}
        The target.

    frame : dataframe or None
        A dataframe containing both `X` and `y`. `None` if
        `output_array_type != "pandas"`.

    categories : list of str or None
        The names of the features that are categorical. `None` if
        `output_array_type == "pandas"`.
    

## _liac_arff_parser#assign:return_type {lead}
find which type (dense or sparse) ARFF type we will have to deal with

## _liac_arff_parser#assign:encode_nominal {lead}
we should not let LIAC-ARFF to encode the nominal attributes with NumPy
arrays to have only numerical values.

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/assign:first_row {lead}
calculate chunksize

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/assign:columns_to_keep {lead}
read arff data with chunks

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/assign:dtypes {lead}
cast the columns frame

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/for:name in frame.columns/if:column_dtype.lower() == "integer"/assign:dtypes[name] {lead}
Use a pandas extension array instead of np.int64 to be able
to support missing values.

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/else/if:isinstance(arff_data, Generator)/else/raise:ValueError {lead}
This should never happen

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/else/if:not is_classification/pass {lead}
No target

## _liac_arff_parser#if:output_arrays_type == "pandas"~1/else/if:y.shape[1] == 1 {lead}
reshape y back to 1-D array, if there is only 1 target column;
back to None if there are not target columns

## _pandas_arff_parser {doc}
ARFF parser using `pandas.read_csv`.

    This parser uses the metadata fetched directly from OpenML and skips the metadata
    headers of ARFF file itself. The data is loaded as a CSV file.

    Parameters
    ----------
    gzip_file : GzipFile instance
        The GZip compressed file with the ARFF formatted payload.

    output_arrays_type : {"numpy", "sparse", "pandas"}
        The type of the arrays that will be returned. The possibilities are:

        - `"numpy"`: both `X` and `y` will be NumPy arrays;
        - `"sparse"`: `X` will be sparse matrix and `y` will be a NumPy array;
        - `"pandas"`: `X` will be a pandas DataFrame and `y` will be either a
          pandas Series or DataFrame.

    openml_columns_info : dict
        The information provided by OpenML regarding the columns of the ARFF
        file.

    feature_names_to_select : list of str
        A list of the feature names to be selected to build `X`.

    target_names_to_select : list of str
        A list of the target names to be selected to build `y`.

    Returns
    -------
    X : {ndarray, sparse matrix, dataframe}
        The data matrix.

    y : {ndarray, dataframe, series}
        The target.

    frame : dataframe or None
        A dataframe containing both `X` and `y`. `None` if
        `output_array_type != "pandas"`.

    categories : list of str or None
        The names of the features that are categorical. `None` if
        `output_array_type == "pandas"`.
    

## _pandas_arff_parser#for:line in gzip_file {lead}
read the file until the data section to skip the ARFF metadata headers

## _pandas_arff_parser#for:name in openml_columns_info/if:column_dtype.lower() == "integer"/assign:dtypes[name] {lead}
Use Int64 to infer missing values from data
XXX: this line is not covered by our tests. Is this really needed?

## _pandas_arff_parser#assign:frame~1 {lead}
ARFF represents missing values with "?"

## _pandas_arff_parser#assign:frame~1/arg:na_values/item:"?" {trail}
missing values are represented by `?`

## _pandas_arff_parser#assign:frame~1/arg:comment {trail}
skip line starting by `%` since they are comments

## _pandas_arff_parser#assign:frame~1/arg:quotechar {trail}
delimiter to use for quoted strings

## _pandas_arff_parser#assign:frame~1/arg:skipinitialspace {trail}
skip spaces after delimiter to follow ARFF specs

## _pandas_arff_parser#assign:single_quote_pattern {lead}
`pd.read_csv` automatically handles double quotes for quoting non-numeric
CSV cell values. Contrary to LIAC-ARFF, `pd.read_csv` cannot be configured to
consider either single quotes and double quotes as valid quoting chars at
the same time since this case does not occur in regular (non-ARFF) CSV files.
To mimic the behavior of LIAC-ARFF parser, we manually strip single quotes
on categories as a post-processing steps if needed.

Note however that we intentionally do not attempt to do this kind of manual
post-processing of (non-categorical) string-typed columns because we cannot
resolve the ambiguity of the case of CSV cell with nesting quoting such as
`"'some string value'"` with pandas.

## load_arff_from_gzip_file {doc}
Load a compressed ARFF file using a given parser.

    Parameters
    ----------
    gzip_file : GzipFile instance
        The file compressed to be read.

    parser : {"pandas", "liac-arff"}
        The parser used to parse the ARFF file. "pandas" is recommended
        but only supports loading dense datasets.

    output_type : {"numpy", "sparse", "pandas"}
        The type of the arrays that will be returned. The possibilities ara:

        - `"numpy"`: both `X` and `y` will be NumPy arrays;
        - `"sparse"`: `X` will be sparse matrix and `y` will be a NumPy array;
        - `"pandas"`: `X` will be a pandas DataFrame and `y` will be either a
          pandas Series or DataFrame.

    openml_columns_info : dict
        The information provided by OpenML regarding the columns of the ARFF
        file.

    feature_names_to_select : list of str
        A list of the feature names to be selected.

    target_names_to_select : list of str
        A list of the target names to be selected.

    Returns
    -------
    X : {ndarray, sparse matrix, dataframe}
        The data matrix.

    y : {ndarray, dataframe, series}
        The target.

    frame : dataframe or None
        A dataframe containing both `X` and `y`. `None` if
        `output_array_type != "pandas"`.

    categories : list of str or None
        The names of the features that are categorical. `None` if
        `output_array_type == "pandas"`.
    
