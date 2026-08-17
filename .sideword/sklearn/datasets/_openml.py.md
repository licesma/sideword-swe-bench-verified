---
style: numpy
---

## _retry_with_clean_cache {doc}
If the first call to the decorated function fails, the local cached
    file is removed, and the function is called again. If ``data_home`` is
    ``None``, then the function is called once.
    

## _retry_on_network_error {doc}
If the function call results in a network error, call the function again
    up to ``n_retries`` times with a ``delay`` between each call. If the error
    has a 412 status code, don't call the function again as this is a specific
    OpenML error.
    The url parameter is used to give more information to the user about the
    error.
    

## _retry_on_network_error.decorator.wrapper#while:True/try/except:(URLError, TimeoutError)/if:isinstance(e, HTTPError) and e.code == 412 {lead}
412 is a specific OpenML error code.

## _open_openml_url {doc}

    Returns a resource from OpenML.org. Caches it to data_home if required.

    Parameters
    ----------
    openml_path : str
        OpenML URL that will be accessed. This will be prefixes with
        _OPENML_PREFIX.

    data_home : str
        Directory to which the files will be cached. If None, no caching will
        be applied.

    n_retries : int, default=3
        Number of retries when HTTP errors are encountered. Error with status
        code 412 won't be retried as they represent OpenML generic errors.

    delay : float, default=1.0
        Number of seconds between retries.

    Returns
    -------
    result : stream
        A stream to the OpenML resource.
    

## _open_openml_url#if:not os.path.exists(local_path)/try/with:TemporaryDirectory(dir=dir_name) {lead}
Create a tmpdir as a subfolder of dir_name where the final file will
be moved to if the download is successful. This guarantees that the
renaming operation to the final location is atomic to ensure the
concurrence safety of the dataset caching mechanism.

## _open_openml_url#return {lead}
XXX: First time, decompression will not be necessary (by using fsrc), but
it will happen nonetheless

## OpenMLError {doc}
HTTP 412 is a specific OpenML error code, indicating a generic error

## _get_json_content_from_openml_api {doc}

    Loads json data from the openml api.

    Parameters
    ----------
    url : str
        The URL to load from. Should be an official OpenML endpoint.

    error_message : str or None
        The error message to raise if an acceptable OpenML error is thrown
        (acceptable error is, e.g., data id not found. Other errors, like 404's
        will throw the native error message).

    data_home : str or None
        Location to cache the response. None if no cache is required.

    n_retries : int, default=3
        Number of retries when HTTP errors are encountered. Error with status
        code 412 won't be retried as they represent OpenML generic errors.

    delay : float, default=1.0
        Number of seconds between retries.

    Returns
    -------
    json_data : json
        the json result from the OpenML server if the call was successful.
        An exception otherwise.
    

## _get_json_content_from_openml_api#try/except:HTTPError/if:error.code != 412 {lead}
412 is an OpenML specific error code, indicating a generic error
(e.g., data not found)

## _get_json_content_from_openml_api#raise:OpenMLError {lead}
412 error, not in except for nicer traceback

## _get_data_info_by_name {doc}

    Utilizes the openml dataset listing api to find a dataset by
    name/version
    OpenML api function:
    https://www.openml.org/api_docs#!/data/get_data_list_data_name_data_name

    Parameters
    ----------
    name : str
        name of the dataset

    version : int or str
        If version is an integer, the exact name/version will be obtained from
        OpenML. If version is a string (value: "active") it will take the first
        version from OpenML that is annotated as active. Any other string
        values except "active" are treated as integer.

    data_home : str or None
        Location to cache the response. None if no cache is required.

    n_retries : int, default=3
        Number of retries when HTTP errors are encountered. Error with status
        code 412 won't be retried as they represent OpenML generic errors.

    delay : float, default=1.0
        Number of seconds between retries.

    Returns
    -------
    first_dataset : json
        json representation of the first dataset object that adhired to the
        search criteria

    

## _get_data_info_by_name#if:version == "active"/assign:url {lead}
situation in which we return the oldest active version

## _get_data_info_by_name#assign:url {lead}
an integer version has been provided

## _get_data_info_by_name#try/except:OpenMLError/assign:url {lead}
we can do this in 1 function call if OpenML does not require the
specification of the dataset status (i.e., return datasets with a
given name / version regardless of active, deactivated, etc. )
TODO: feature request OpenML.

## _get_data_description_by_id#assign:url {lead}
OpenML API function: https://www.openml.org/api_docs#!/data/get_data_id

## _get_data_features#assign:url {lead}
OpenML function:
https://www.openml.org/api_docs#!/data/get_data_features_id

## _get_data_qualities#assign:url {lead}
OpenML API function:
https://www.openml.org/api_docs#!/data/get_data_qualities_id

## _get_data_qualities#return {lead}
the qualities might not be available, but we still try to process
the data

## _get_num_samples {doc}
Get the number of samples from data qualities.

    Parameters
    ----------
    data_qualities : list of dict
        Used to retrieve the number of instances (samples) in the dataset.

    Returns
    -------
    n_samples : int
        The number of samples in the dataset or -1 if data qualities are
        unavailable.
    

## _get_num_samples#assign:default_n_samples {lead}
If the data qualities are unavailable, we return -1

## _load_arff_response {doc}
Load the ARFF data associated with the OpenML URL.

    In addition of loading the data, this function will also check the
    integrity of the downloaded file from OpenML using MD5 checksum.

    Parameters
    ----------
    url : str
        The URL of the ARFF file on OpenML.

    data_home : str
        The location where to cache the data.

    parser : {"liac-arff", "pandas"}
        The parser used to parse the ARFF file.

    output_type : {"numpy", "pandas", "sparse"}
        The type of the arrays that will be returned. The possibilities are:

        - `"numpy"`: both `X` and `y` will be NumPy arrays;
        - `"sparse"`: `X` will be sparse matrix and `y` will be a NumPy array;
        - `"pandas"`: `X` will be a pandas DataFrame and `y` will be either a
          pandas Series or DataFrame.

    openml_columns_info : dict
        The information provided by OpenML regarding the columns of the ARFF
        file.

    feature_names_to_select : list of str
        The list of the features to be selected.

    target_names_to_select : list of str
        The list of the target variables to be selected.

    shape : tuple or None
        With `parser="liac-arff"`, when using a generator to load the data,
        one needs to provide the shape of the data beforehand.

    md5_checksum : str
        The MD5 checksum provided by OpenML to check the data integrity.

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
    

## _download_data_to_bunch {doc}
Download ARFF data, load it to a specific container and create to Bunch.

    This function has a mechanism to retry/cache/clean the data.

    Parameters
    ----------
    url : str
        The URL of the ARFF file on OpenML.

    sparse : bool
        Whether the dataset is expected to use the sparse ARFF format.

    data_home : str
        The location where to cache the data.

    as_frame : bool
        Whether or not to return the data into a pandas DataFrame.

    openml_columns_info : list of dict
        The information regarding the columns provided by OpenML for the
        ARFF dataset. The information is stored as a list of dictionaries.

    data_columns : list of str
        The list of the features to be selected.

    target_columns : list of str
        The list of the target variables to be selected.

    shape : tuple or None
        With `parser="liac-arff"`, when using a generator to load the data,
        one needs to provide the shape of the data beforehand.

    md5_checksum : str
        The MD5 checksum provided by OpenML to check the data integrity.

    n_retries : int, default=3
        Number of retries when HTTP errors are encountered. Error with status
        code 412 won't be retried as they represent OpenML generic errors.

    delay : float, default=1.0
        Number of seconds between retries.

    parser : {"liac-arff", "pandas"}
        The parser used to parse the ARFF file.

    Returns
    -------
    data : :class:`~sklearn.utils.Bunch`
        Dictionary-like object, with the following attributes.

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
    

## _download_data_to_bunch#assign:features_dict {lead}
Prepare which columns and data types should be returned for the X and y

## _download_data_to_bunch#call:_verify_target_data_type {lead}
XXX: target columns should all be categorical or all numeric

## _verify_target_data_type#if:not isinstance(target_columns, list) {lead}
verifies the data type of the y array in case there are multiple targets
(throws an error if these targets do not comply with sklearn support)

## _verify_target_data_type#for:target_column in target_columns/if:features_dict[target_column]["is_ignore"] == "true" {lead}
note: we compare to a string, not boolean

## _valid_data_column_names#assign:valid_data_column_names {lead}
logic for determining on which columns can be learned. Note that from the
OpenML guide follows that columns that have the `is_row_identifier` or
`is_ignore` flag, these can not be learned on. Also target columns are
excluded.

## fetch_openml {doc}
Fetch dataset from openml by name or dataset id.

    Datasets are uniquely identified by either an integer ID or by a
    combination of name and version (i.e. there might be multiple
    versions of the 'iris' dataset). Please give either name or data_id
    (not both). In case a name is given, a version can also be
    provided.

    Read more in the :ref:`User Guide <openml>`.

    .. versionadded:: 0.20

    .. note:: EXPERIMENTAL

        The API is experimental (particularly the return value structure),
        and might have small backward-incompatible changes without notice
        or warning in future releases.

    Parameters
    ----------
    name : str, default=None
        String identifier of the dataset. Note that OpenML can have multiple
        datasets with the same name.

    version : int or 'active', default='active'
        Version of the dataset. Can only be provided if also ``name`` is given.
        If 'active' the oldest version that's still active is used. Since
        there may be more than one active version of a dataset, and those
        versions may fundamentally be different from one another, setting an
        exact version is highly recommended.

    data_id : int, default=None
        OpenML ID of the dataset. The most specific way of retrieving a
        dataset. If data_id is not given, name (and potential version) are
        used to obtain a dataset.

    data_home : str, default=None
        Specify another download and cache folder for the data sets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    target_column : str, list or None, default='default-target'
        Specify the column name in the data to use as target. If
        'default-target', the standard target column a stored on the server
        is used. If ``None``, all columns are returned as data and the
        target is ``None``. If list (of strings), all columns with these names
        are returned as multi-target (Note: not all scikit-learn classifiers
        can handle all types of multi-output combinations).

    cache : bool, default=True
        Whether to cache the downloaded datasets into `data_home`.

    return_X_y : bool, default=False
        If True, returns ``(data, target)`` instead of a Bunch object. See
        below for more information about the `data` and `target` objects.

    as_frame : bool or 'auto', default='auto'
        If True, the data is a pandas DataFrame including columns with
        appropriate dtypes (numeric, string or categorical). The target is
        a pandas DataFrame or Series depending on the number of target_columns.
        The Bunch will contain a ``frame`` attribute with the target and the
        data. If ``return_X_y`` is True, then ``(data, target)`` will be pandas
        DataFrames or Series as describe above.

        If `as_frame` is 'auto', the data and target will be converted to
        DataFrame or Series as if `as_frame` is set to True, unless the dataset
        is stored in sparse format.

        If `as_frame` is False, the data and target will be NumPy arrays and
        the `data` will only contain numerical values when `parser="liac-arff"`
        where the categories are provided in the attribute `categories` of the
        `Bunch` instance. When `parser="pandas"`, no ordinal encoding is made.

        .. versionchanged:: 0.24
           The default value of `as_frame` changed from `False` to `'auto'`
           in 0.24.

    n_retries : int, default=3
        Number of retries when HTTP errors or network timeouts are encountered.
        Error with status code 412 won't be retried as they represent OpenML
        generic errors.

    delay : float, default=1.0
        Number of seconds between retries.

    parser : {"auto", "pandas", "liac-arff"}, default="liac-arff"
        Parser used to load the ARFF file. Two parsers are implemented:

        - `"pandas"`: this is the most efficient parser. However, it requires
          pandas to be installed and can only open dense datasets.
        - `"liac-arff"`: this is a pure Python ARFF parser that is much less
          memory- and CPU-efficient. It deals with sparse ARFF dataset.

        If `"auto"` (future default), the parser is chosen automatically such that
        `"liac-arff"` is selected for sparse ARFF datasets, otherwise
        `"pandas"` is selected.

        .. versionadded:: 1.2
        .. versionchanged:: 1.4
           The default value of `parser` will change from `"liac-arff"` to
           `"auto"` in 1.4. You can set `parser="auto"` to silence this
           warning. Therefore, an `ImportError` will be raised from 1.4 if
           the dataset is dense and pandas is not installed.

    Returns
    -------
    data : :class:`~sklearn.utils.Bunch`
        Dictionary-like object, with the following attributes.

        data : np.array, scipy.sparse.csr_matrix of floats, or pandas DataFrame
            The feature matrix. Categorical features are encoded as ordinals.
        target : np.array, pandas Series or DataFrame
            The regression target or classification labels, if applicable.
            Dtype is float if numeric, and object if categorical. If
            ``as_frame`` is True, ``target`` is a pandas object.
        DESCR : str
            The full description of the dataset.
        feature_names : list
            The names of the dataset columns.
        target_names: list
            The names of the target columns.

        .. versionadded:: 0.22

        categories : dict or None
            Maps each categorical feature name to a list of values, such
            that the value encoded as i is ith in the list. If ``as_frame``
            is True, this is None.
        details : dict
            More metadata from OpenML.
        frame : pandas DataFrame
            Only present when `as_frame=True`. DataFrame with ``data`` and
            ``target``.

    (data, target) : tuple if ``return_X_y`` is True

        .. note:: EXPERIMENTAL

            This interface is **experimental** and subsequent releases may
            change attributes without notice (although there should only be
            minor changes to ``data`` and ``target``).

        Missing values in the 'data' are represented as NaN's. Missing values
        in 'target' are represented as NaN's (numerical target) or None
        (categorical target).

    Notes
    -----
    The `"pandas"` and `"liac-arff"` parsers can lead to different data types
    in the output. The notable differences are the following:

    - The `"liac-arff"` parser always encodes categorical features as `str` objects.
      To the contrary, the `"pandas"` parser instead infers the type while
      reading and numerical categories will be casted into integers whenever
      possible.
    - The `"liac-arff"` parser uses float64 to encode numerical features
      tagged as 'REAL' and 'NUMERICAL' in the metadata. The `"pandas"`
      parser instead infers if these numerical features corresponds
      to integers and uses panda's Integer extension dtype.
    - In particular, classification datasets with integer categories are
      typically loaded as such `(0, 1, ...)` with the `"pandas"` parser while
      `"liac-arff"` will force the use of string encoded class labels such as
      `"0"`, `"1"` and so on.
    - The `"pandas"` parser will not strip single quotes - i.e. `'` - from
      string columns. For instance, a string `'my string'` will be kept as is
      while the `"liac-arff"` parser will strip the single quotes. For
      categorical columns, the single quotes are stripped from the values.

    In addition, when `as_frame=False` is used, the `"liac-arff"` parser
    returns ordinally encoded data where the categories are provided in the
    attribute `categories` of the `Bunch` instance. Instead, `"pandas"` returns
    a NumPy array were the categories are not encoded.
    

## fetch_openml#if:cache is False/assign:data_home {lead}
no caching will be applied

## fetch_openml#if:name is not None {lead}
check valid function arguments. data_id XOR (name, version) should be
provided

## fetch_openml#if:name is not None/assign:name {lead}
OpenML is case-insensitive, but the caching mechanism is not
convert all data names (str) to lower case

## fetch_openml#if:name is not None/elif:data_id is not None/if:version != "active" {lead}
from the previous if statement, it is given that name is None

## fetch_openml#assign:valid_parsers {lead}
TODO(1.4): remove "warn" from the valid parser

## fetch_openml#if:parser == "warn"/assign:parser {lead}
TODO(1.4): remove this warning

## fetch_openml#if:as_frame or parser_ == "pandas"/try/except:ImportError/if:as_frame/else/if:parser == "auto"/call:warn {lead}
TODO(1.4): In version 1.4, we will raise an error instead of
a warning.

## fetch_openml#assign:features_list {lead}
download data features, meta-info about column types

## fetch_openml#if:target_column == "default-target"/assign:target_columns {lead}
determines the default target based on the data feature results
(which is currently more reliable than the data description;
see issue: https://github.com/openml/OpenML/issues/768)

## fetch_openml#if:target_column == "default-target"/elif:isinstance(target_column, str)/assign:target_columns {lead}
for code-simplicity, make target_column by default a list

## fetch_openml#if:not return_sparse {lead}
determine arff encoding to return

## fetch_openml#if:not return_sparse/assign:data_qualities {lead}
The shape must include the ignored features to keep the right indexes
during the arff data conversion.

## fetch_openml#assign:url {lead}
obtain the data
