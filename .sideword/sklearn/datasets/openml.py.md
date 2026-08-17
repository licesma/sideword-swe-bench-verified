---
style: numpy
---

## _retry_with_clean_cache {doc}
If the first call to the decorated function fails, the local cached
    file is removed, and the function is called again. If ``data_home`` is
    ``None``, then the function is called once.
    

## _open_openml_url {doc}

    Returns a resource from OpenML.org. Caches it to data_home if required.

    Parameters
    ----------
    openml_path : str
        OpenML URL that will be accessed. This will be prefixes with
        _OPENML_PREFIX

    data_home : str
        Directory to which the files will be cached. If None, no caching will
        be applied.

    Returns
    -------
    result : stream
        A stream to the OpenML resource
    

## _open_openml_url#if:not os.path.exists(local_path)/try~1/except:OSError/pass {lead}
potentially, the directory has been created already

## _open_openml_url#return {lead}
XXX: First time, decompression will not be necessary (by using fsrc), but
it will happen nonetheless

## _get_json_content_from_openml_api {doc}

    Loads json data from the openml api

    Parameters
    ----------
    url : str
        The URL to load from. Should be an official OpenML endpoint

    error_message : str or None
        The error message to raise if an acceptable OpenML error is thrown
        (acceptable error is, e.g., data id not found. Other errors, like 404's
        will throw the native error message)

    raise_if_error : bool
        Whether to raise an error if OpenML returns an acceptable error (e.g.,
        date not found). If this argument is set to False, a None is returned
        in case of acceptable errors. Note that all other errors (e.g., 404)
        will still be raised as normal.

    data_home : str or None
        Location to cache the response. None if no cache is required.

    Returns
    -------
    json_data : json or None
        the json result from the OpenML server if the call was successful;
        None otherwise iff raise_if_error was set to False and the error was
        ``acceptable``
    

## _get_json_content_from_openml_api#try/except:HTTPError/if:error.code != 412 {lead}
412 is an OpenML specific error code, indicating a generic error
(e.g., data not found)

## _get_json_content_from_openml_api#if:raise_if_error {lead}
412 error, not in except for nicer traceback

## _split_sparse_columns {doc}

    obtains several columns from sparse arff representation. Additionally, the
    column indices are re-labelled, given the columns that are not included.
    (e.g., when including [1, 2, 3], the columns will be relabelled to
    [0, 1, 2])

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

## _convert_arff_data {doc}

    converts the arff object into the appropriate matrix type (np.array or
    scipy.sparse.csr_matrix) based on the 'data part' (i.e., in the
    liac-arff dict, the object from the 'data' key)

    Parameters
    ----------
    arff_data : list or dict
        as obtained from liac-arff object

    col_slice_x : list
        The column indices that are sliced from the original array to return
        as X data

    col_slice_y : list
        The column indices that are sliced from the original array to return
        as y data

    Returns
    -------
    X : np.array or scipy.sparse.csr_matrix
    y : np.array
    

## _convert_arff_data#if:isinstance(arff_data, list)/else/raise:ValueError {lead}
This should never happen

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

    Returns
    -------
    first_dataset : json
        json representation of the first dataset object that adhired to the
        search criteria

    

## _get_data_info_by_name#if:version == "active"/assign:url {lead}
situation in which we return the oldest active version

## _get_data_info_by_name#assign:url {lead}
an integer version has been provided

## _get_data_info_by_name#if:json_data is None/assign:url {lead}
we can do this in 1 function call if OpenML does not require the
specification of the dataset status (i.e., return datasets with a
given name / version regardless of active, deactivated, etc. )
TODO: feature request OpenML.

## _get_data_description_by_id#assign:url {lead}
OpenML API function: https://www.openml.org/api_docs#!/data/get_data_id

## _get_data_features#assign:url {lead}
OpenML function:
https://www.openml.org/api_docs#!/data/get_data_features_id

## _download_data_arff#assign:url {lead}
Accesses an ARFF file on the OpenML server. Documentation:
https://www.openml.org/api_data_docs#!/data/get_download_id
encode_nominal argument is to ensure unit testing, do not alter in
production!

## _verify_target_data_type#if:not isinstance(target_columns, list) {lead}
verifies the data type of the y array in case there are multiple targets
(throws an error if these targets do not comply with sklearn support)

## _verify_target_data_type#for:target_column in target_columns/if:features_dict[target_column]['is_ignore'] == 'true' {lead}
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

    .. note:: EXPERIMENTAL

        The API is experimental in version 0.20 (particularly the return value
        structure), and might have small backward-incompatible changes in
        future releases.

    Parameters
    ----------
    name : str or None
        String identifier of the dataset. Note that OpenML can have multiple
        datasets with the same name.

    version : integer or 'active', default='active'
        Version of the dataset. Can only be provided if also ``name`` is given.
        If 'active' the oldest version that's still active is used. Since
        there may be more than one active version of a dataset, and those
        versions may fundamentally be different from one another, setting an
        exact version is highly recommended.

    data_id : int or None
        OpenML ID of the dataset. The most specific way of retrieving a
        dataset. If data_id is not given, name (and potential version) are
        used to obtain a dataset.

    data_home : string or None, default None
        Specify another download and cache folder for the data sets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    target_column : string, list or None, default 'default-target'
        Specify the column name in the data to use as target. If
        'default-target', the standard target column a stored on the server
        is used. If ``None``, all columns are returned as data and the
        target is ``None``. If list (of strings), all columns with these names
        are returned as multi-target (Note: not all scikit-learn classifiers
        can handle all types of multi-output combinations)

    cache : boolean, default=True
        Whether to cache downloaded datasets using joblib.

    return_X_y : boolean, default=False.
        If True, returns ``(data, target)`` instead of a Bunch object. See
        below for more information about the `data` and `target` objects.

    Returns
    -------

    data : Bunch
        Dictionary-like object, with attributes:

        data : np.array or scipy.sparse.csr_matrix of floats
            The feature matrix. Categorical features are encoded as ordinals.
        target : np.array
            The regression target or classification labels, if applicable.
            Dtype is float if numeric, and object if categorical.
        DESCR : str
            The full description of the dataset
        feature_names : list
            The names of the dataset columns
        categories : dict
            Maps each categorical feature name to a list of values, such
            that the value encoded as i is ith in the list.
        details : dict
            More metadata from OpenML

    (data, target) : tuple if ``return_X_y`` is True

        .. note:: EXPERIMENTAL

            This interface is **experimental** as at version 0.20 and
            subsequent releases may change attributes without notice
            (although there should only be minor changes to ``data``
            and ``target``).

        Missing values in the 'data' are represented as NaN's. Missing values
        in 'target' are represented as NaN's (numerical target) or None
        (categorical target)
    

## fetch_openml#if:cache is False/assign:data_home {lead}
no caching will be applied

## fetch_openml#if:name is not None {lead}
check valid function arguments. data_id XOR (name, version) should be
provided

## fetch_openml#if:name is not None/assign:name {lead}
OpenML is case-insensitive, but the caching mechanism is not
convert all data names (str) to lower case

## fetch_openml#if:name is not None/elif:data_id is not None/if:version is not "active" {lead}
from the previous if statement, it is given that name is None

## fetch_openml#assign:features_list {lead}
download data features, meta-info about column types

## fetch_openml#if:target_column == "default-target"/assign:target_column {lead}
determines the default target based on the data feature results
(which is currently more reliable than the data description;
see issue: https://github.com/openml/OpenML/issues/768)

## fetch_openml#if:target_column == "default-target"/elif:isinstance(target_column, str)/assign:target_column {lead}
for code-simplicity, make target_column by default a list

## fetch_openml#assign:features_dict {lead}
prepare which columns and data types should be returned for the X and y

## fetch_openml#call:_verify_target_data_type {lead}
XXX: col_slice_y should be all nominal or all numeric

## fetch_openml#assign:return_sparse {lead}
determine arff encoding to return

## fetch_openml#assign:arff {lead}
obtain the data

## fetch_openml#assign:nominal_attributes {lead}
nominal attributes is a dict mapping from the attribute name to the
possible values. Includes also the target column (which will be popped
off below, before it will be packed in the Bunch object)

## fetch_openml#if:not is_classification/pass {lead}
No target

## fetch_openml#if:y.shape[1] == 1 {lead}
reshape y back to 1-D array, if there is only 1 target column; back
to None if there are not target columns
