---
style: numpy
---

## maybe_default_fill_value#if:"_FillValue" not in var.attrs and "_FillValue" not in var.encoding and np.issubdtype(var.dtype, np.floating) {lead}
make NaN the fill value for float types:

## _infer_dtype {doc}
Given an object array with no missing values, infer its dtype from its
    first element
    

## _infer_dtype#if:isinstance(element, bytes) {lead}
We use the base types to avoid subclasses of bytes and str (which might
not play nice with e.g. hdf5 datatypes), such as those from numpy

## _copy_with_dtype {doc}
Create a copy of an array with the given dtype.

    We use this instead of np.array() to ensure that custom object dtypes end
    up on the resulting array.
    

## ensure_dtype_not_object#if:var.dtype.kind == "O" {lead}
TODO: move this from conventions to backends? (it's not CF related)

## ensure_dtype_not_object#if:var.dtype.kind == "O"/if:missing.any()/assign:non_missing_values {lead}
nb. this will fail for dask.array data

## ensure_dtype_not_object#if:var.dtype.kind == "O"/if:missing.any()/if:strings.is_bytes_dtype(inferred_dtype) {lead}
There is no safe bit-pattern for NA in typical binary string
formats, we so can't set a fill_value. Unfortunately, this means
we can't distinguish between missing values and empty strings.

## ensure_dtype_not_object#if:var.dtype.kind == "O"/if:missing.any()/if:strings.is_bytes_dtype(inferred_dtype)/else/if:not np.issubdtype(inferred_dtype, np.floating) {lead}
insist on using float for numeric values

## encode_cf_variable {doc}

    Converts an Variable into an Variable which follows some
    of the CF conventions:

        - Nans are masked using _FillValue (or the deprecated missing_value)
        - Rescaling via: scale_factor and add_offset
        - datetimes are converted to the CF 'units since time' format
        - dtype encodings are enforced.

    Parameters
    ----------
    var : Variable
        A variable holding un-encoded data.

    Returns
    -------
    out : Variable
        A variable which has been encoded as described above.
    

## encode_cf_variable#assign:var~1 {lead}
TODO(shoyer): convert all of these to use coders, too:

## decode_cf_variable {doc}

    Decodes a variable which may hold CF encoded information.

    This includes variables that have been masked and scaled, which
    hold CF style time variables (this is almost always the case if
    the dataset has been serialized) and which have strings encoded
    as character arrays.

    Parameters
    ----------
    name : str
        Name of the variable. Used for better error messages.
    var : Variable
        A variable holding potentially CF encoded information.
    concat_characters : bool
        Should character arrays be concatenated to strings, for
        example: ["h", "e", "l", "l", "o"] -> "hello"
    mask_and_scale : bool
        Lazily scale (using scale_factor and add_offset) and mask
        (using _FillValue). If the _Unsigned attribute is present
        treat integer arrays as unsigned.
    decode_times : bool
        Decode cf times ("hours since 2000-01-01") to np.datetime64.
    decode_endianness : bool
        Decode arrays from non-native to native endianness.
    stack_char_dim : bool
        Whether to stack characters into bytes along the last dimension of this
        array. Passed as an argument because we need to look at the full
        dataset to figure out if this is appropriate.
    use_cftime : bool, optional
        Only relevant if encoded dates come from a standard calendar
        (e.g. "gregorian", "proleptic_gregorian", "standard", or not
        specified).  If None (default), attempt to decode times to
        ``np.datetime64[ns]`` objects; if this is not possible, decode times to
        ``cftime.datetime`` objects. If True, always decode times to
        ``cftime.datetime`` objects, regardless of whether or not they can be
        represented using ``np.datetime64[ns]`` objects.  If False, always
        decode times to ``np.datetime64[ns]`` objects; if this is not possible
        raise an error.

    Returns
    -------
    out : Variable
        A variable holding the decoded equivalent of var.
    

## decode_cf_variable#if:_contains_datetime_like_objects(var) {lead}
Ensure datetime-like Variables are passed through unmodified (GH 6453)

## decode_cf_variable#assign:dimensions, data, attributes, encoding/arg:var {post}
TODO(shoyer): convert everything below to use coders

## decode_cf_variable#if:decode_endianness and not data.dtype.isnative/assign:data {lead}
do this last, so it's only done if we didn't already unmask/scale

## _update_bounds_attributes {doc}
Adds time attributes to time bounds variables.

    Variables handling time bounds ("Cell boundaries" in the CF
    conventions) do not necessarily carry the necessary attributes to be
    decoded. This copies the attributes from the time variable to the
    associated boundaries.

    See Also:

    http://cfconventions.org/Data/cf-conventions/cf-conventions-1.7/
         cf-conventions.html#cell-boundaries

    https://github.com/pydata/xarray/issues/2565
    

## _update_bounds_attributes#for:v in variables.values() {lead}
For all time variables with bounds

## _update_bounds_encoding {doc}
Adds time encoding to time bounds variables.

    Variables handling time bounds ("Cell boundaries" in the CF
    conventions) do not necessarily carry the necessary attributes to be
    decoded. This copies the encoding from the time variable to the
    associated bounds variable so that we write CF-compliant files.

    See Also:

    http://cfconventions.org/Data/cf-conventions/cf-conventions-1.7/
         cf-conventions.html#cell-boundaries

    https://github.com/pydata/xarray/issues/2565
    

## _update_bounds_encoding#for:v in variables.values() {lead}
For all time variables with bounds

## decode_cf_variables {doc}

    Decode several CF encoded variables.

    See: decode_cf_variable
    

## decode_cf_variables.stackable#if:dim in variables {lead}
figure out if a dimension can be concatenated over

## decode_cf_variables#if:decode_times {lead}
Time bounds coordinates might miss the decoding attributes

## decode_cf {doc}
Decode the given Dataset or Datastore according to CF conventions into
    a new Dataset.

    Parameters
    ----------
    obj : Dataset or DataStore
        Object to decode.
    concat_characters : bool, optional
        Should character arrays be concatenated to strings, for
        example: ["h", "e", "l", "l", "o"] -> "hello"
    mask_and_scale : bool, optional
        Lazily scale (using scale_factor and add_offset) and mask
        (using _FillValue).
    decode_times : bool, optional
        Decode cf times (e.g., integers since "hours since 2000-01-01") to
        np.datetime64.
    decode_coords : bool or {"coordinates", "all"}, optional
        Controls which variables are set as coordinate variables:

        - "coordinates" or True: Set variables referred to in the
          ``'coordinates'`` attribute of the datasets or individual variables
          as coordinate variables.
        - "all": Set variables referred to in  ``'grid_mapping'``, ``'bounds'`` and
          other attributes as coordinate variables.
    drop_variables : str or iterable, optional
        A variable or list of variables to exclude from being parsed from the
        dataset. This may be useful to drop variables with problems or
        inconsistent values.
    use_cftime : bool, optional
        Only relevant if encoded dates come from a standard calendar
        (e.g. "gregorian", "proleptic_gregorian", "standard", or not
        specified).  If None (default), attempt to decode times to
        ``np.datetime64[ns]`` objects; if this is not possible, decode times to
        ``cftime.datetime`` objects. If True, always decode times to
        ``cftime.datetime`` objects, regardless of whether or not they can be
        represented using ``np.datetime64[ns]`` objects.  If False, always
        decode times to ``np.datetime64[ns]`` objects; if this is not possible
        raise an error.
    decode_timedelta : bool, optional
        If True, decode variables and coordinates with time units in
        {"days", "hours", "minutes", "seconds", "milliseconds", "microseconds"}
        into timedelta objects. If False, leave them encoded as numbers.
        If None (default), assume the same value of decode_time.

    Returns
    -------
    decoded : Dataset
    

## cf_decoder {doc}

    Decode a set of CF encoded variables and attributes.

    Parameters
    ----------
    variables : dict
        A dictionary mapping from variable name to xarray.Variable
    attributes : dict
        A dictionary mapping from attribute name to value
    concat_characters : bool
        Should character arrays be concatenated to strings, for
        example: ["h", "e", "l", "l", "o"] -> "hello"
    mask_and_scale : bool
        Lazily scale (using scale_factor and add_offset) and mask
        (using _FillValue).
    decode_times : bool
        Decode cf times ("hours since 2000-01-01") to np.datetime64.

    Returns
    -------
    decoded_variables : dict
        A dictionary mapping from variable name to xarray.Variable objects.
    decoded_attributes : dict
        A dictionary mapping from attribute name to values.

    See Also
    --------
    decode_cf_variable
    

## _encode_coordinates#assign:non_dim_coord_names {lead}
calculate global and variable specific coordinates

## _encode_coordinates#assign:written_coords {lead}
keep track of variable names written to file under the "coordinates" attributes

## _encode_coordinates#for:name, var in variables.items()/if:"coordinates" in attrs and attrs.get("coordinates") is None or "coordinates" in encoding and encoding.get("coordinates") is None {lead}
if coordinates set to None, don't write coordinates attribute

## _encode_coordinates#for:name, var in variables.items()/if:"coordinates" in attrs and attrs.get("coordinates") is None or "coordinates" in encoding and encoding.get("coordinates") is None/call:attrs.pop {lead}
make sure "coordinates" is removed from attrs/encoding

## _encode_coordinates#for:name, var in variables.items()/assign:coords_str {lead}
this will copy coordinates from encoding to attrs if "coordinates" in attrs
after the next line, "coordinates" is never in encoding
we get support for attrs["coordinates"] for free.

## _encode_coordinates#call:global_coordinates.difference_update {lead}
These coordinates are not associated with any particular variables, so we
save them under a global 'coordinates' attribute so xarray can roundtrip
the dataset faithfully. Because this serialization goes beyond CF
conventions, only do it if necessary.
Reference discussion:
http://mailman.cgd.ucar.edu/pipermail/cf-metadata/2014/007571.html

## encode_dataset_coordinates {doc}
Encode coordinates on the given dataset object into variable specific
    and global attributes.

    When possible, this is done according to CF conventions.

    Parameters
    ----------
    dataset : Dataset
        Object to encode.

    Returns
    -------
    variables : dict
    attrs : dict
    

## cf_encoder {doc}

    Encode a set of CF encoded variables and attributes.
    Takes a dicts of variables and attributes and encodes them
    to conform to CF conventions as much as possible.
    This includes masking, scaling, character array handling,
    and CF-time encoding.

    Parameters
    ----------
    variables : dict
        A dictionary mapping from variable name to xarray.Variable
    attributes : dict
        A dictionary mapping from attribute name to value

    Returns
    -------
    encoded_variables : dict
        A dictionary mapping from variable name to xarray.Variable,
    encoded_attributes : dict
        A dictionary mapping from attribute name to value

    See Also
    --------
    decode_cf_variable, encode_cf_variable
    

## cf_encoder#call:_update_bounds_encoding {lead}
add encoding for time bounds variables if present.

## cf_encoder#for:var in new_vars.values() {lead}
Remove attrs from bounds variables (issue #2921)

## cf_encoder#for:var in new_vars.values()/if:bounds and bounds in new_vars/for:attr in [ "units", "standard_name", "axis", "positive", "calendar", "long_name", "leap_month", "leap_year", "month_lengths", ] {lead}
see http://cfconventions.org/cf-conventions/cf-conventions.html#cell-boundaries
