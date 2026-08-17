---
style: numpy
---

## Context {doc}
object carrying the information of a call

## broadcast_dimension_size {doc}
Extract dimension sizes from a dictionary of variables.

    Raises ValueError if any dimensions have different sizes.
    

## MergeError {doc}
Error class for merge failures due to incompatible arguments.

## MergeError {post}
inherits from ValueError for backward compatibility
TODO: move this to an xarray.exceptions module?

## unique_variable {doc}
Return the unique variable from a list of variables or raise MergeError.

    Parameters
    ----------
    name : hashable
        Name for this variable.
    variables : list of Variable
        List of Variable objects, all of which go by the same name in different
        inputs.
    compat : {"identical", "equals", "broadcast_equals", "no_conflicts", "override"}, optional
        Type of equality check to use.
    equals : None or bool, optional
        corresponding to result of compat test

    Returns
    -------
    Variable to use in the result.

    Raises
    ------
    MergeError: if any of the variables are not equal.
    

## unique_variable#if:equals is None/for:var in variables[1:] {lead}
first check without comparing values i.e. no computes

## unique_variable#if:equals is None/if:equals is None/assign:out {lead}
now compare values with minimum number of computes

## _assert_prioritized_valid {doc}
Make sure that elements given in prioritized will not corrupt any
    index given in grouped.
    

## _assert_prioritized_valid#for:index_id, index_coord_names in grouped_by_index.items() {lead}
An index may be corrupted when the set of its corresponding coordinate name(s)
partially overlaps the set of names given in prioritized

## merge_collected {doc}
Merge dicts of variables, while resolving conflicts appropriately.

    Parameters
    ----------
    grouped : mapping
    prioritized : mapping
    compat : str
        Type of equality check to use when checking for conflicts.
    combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                    "override"} or callable, default: "override"
        A callable or a string indicating how to combine attrs of the objects being
        merged:

        - "drop": empty attrs on returned Dataset.
        - "identical": all attrs must be the same on every object.
        - "no_conflicts": attrs from all objects are combined, any that have
          the same name must also have the same value.
        - "drop_conflicts": attrs from all objects are combined, any that have
          the same name but different values are dropped.
        - "override": skip comparing and copy attrs from the first dataset to
          the result.

        If a callable, it must expect a sequence of ``attrs`` dicts and a context object
        as its only parameters.
    equals : mapping, optional
        corresponding to result of compat test

    Returns
    -------
    Dict with keys taken by the union of keys on list_of_mappings,
    and Variable values corresponding to those that should be found on the
    merged result.
    

## merge_collected#for:name, elements_list in grouped.items()/if:name in prioritized/else/if:indexed_elements/assign:variable, index {lead}
TODO(shoyer): consider adjusting this logic. Are we really
OK throwing away variable without an index in favor of
indexed variables, without even checking if values match?

## merge_collected#for:name, elements_list in grouped.items()/if:name in prioritized/else/if:indexed_elements/else/try/except:MergeError/if:compat != "minimal"/raise {lead}
we need more than "minimal" compatibility (for which
we drop conflicting coordinates)

## collect_variables_and_indexes {doc}
Collect variables and indexes from list of mappings of xarray objects.

    Mappings must either be Dataset objects, or have values of one of the
    following types:
    - an xarray.Variable
    - a tuple `(dims, data[, attrs[, encoding]])` that can be converted in
      an xarray.Variable
    - or an xarray.DataArray

    If a mapping of indexes is given, those indexes are assigned to all variables
    with a matching key/name.

    

## collect_variables_and_indexes#for:mapping in list_of_mappings/for:name, variable in mapping.items()/if:isinstance(variable, DataArray)/assign:coords {trail}
use private API for speed

## collect_variables_and_indexes#for:mapping in list_of_mappings/for:name, variable in mapping.items()/if:isinstance(variable, DataArray)/call:coords.pop {lead}
explicitly overwritten variables should take precedence

## collect_from_coordinates {doc}
Collect variables and indexes to be merged from Coordinate objects.

## merge_coordinates_without_align {doc}
Merge variables/indexes from coordinates without automatic alignments.

    This function is used for merging coordinate from pre-existing xarray
    objects.
    

## merge_coordinates_without_align#assign:merged_coords, merged_indexes {lead}
TODO: indexes should probably be filtered in collected elements
before merging them

## determine_coords {doc}
Given a list of dicts with xarray object values, identify coordinates.

    Parameters
    ----------
    list_of_mappings : list of dict or list of Dataset
        Of the same form as the arguments to expand_variable_dicts.

    Returns
    -------
    coord_names : set of variable names
    noncoord_names : set of variable names
        All variable found in the input should appear in either the set of
        coordinate or non-coordinate names.
    

## determine_coords#for:mapping in list_of_mappings/if:isinstance(mapping, Dataset)/else/for:name, var in mapping.items()/if:isinstance(var, DataArray)/assign:coords/arg:var._coords {trail}
use private API for speed

## determine_coords#for:mapping in list_of_mappings/if:isinstance(mapping, Dataset)/else/for:name, var in mapping.items()/if:isinstance(var, DataArray)/call:coords.discard {lead}
explicitly overwritten variables should take precedence

## coerce_pandas_values {doc}
Convert pandas values found in a list of labeled objects.

    Parameters
    ----------
    objects : list of Dataset or mapping
        The mappings may contain any sort of objects coercible to
        xarray.Variables as keys, including pandas objects.

    Returns
    -------
    List of Dataset or dictionary objects. Any inputs or values in the inputs
    that were pandas objects have been converted into native xarray objects.
    

## _get_priority_vars_and_indexes {doc}
Extract the priority variable from a list of mappings.

    We need this method because in some cases the priority argument itself
    might have conflicting values (e.g., if it is a dict with two DataArray
    values with conflicting coordinate values).

    Parameters
    ----------
    objects : list of dict-like of Variable
        Dictionaries in which to find the priority variables.
    priority_arg : int or None
        Integer object whose variable should take priority.
    compat : {"identical", "equals", "broadcast_equals", "no_conflicts", "override"}, optional
        String indicating how to compare non-concatenated variables of the same name for
        potential conflicts. This is passed down to merge.

        - "broadcast_equals": all values must be equal when variables are
          broadcast against each other to ensure common dimensions.
        - "equals": all values and dimensions must be the same.
        - "identical": all values, dimensions and attributes must be the
          same.
        - "no_conflicts": only values which are not null in both datasets
          must be equal. The returned dataset then contains the combination
          of all non-null values.
        - "override": skip comparing and pick variable from first dataset

    Returns
    -------
    A dictionary of variables and associated indexes (if any) to prioritize.
    

## merge_coords {doc}
Merge coordinate variables.

    See merge_core below for argument descriptions. This works similarly to
    merge_core, except everything we don't worry about whether variables are
    coordinates or not.
    

## merge_data_and_coords {doc}
Used in Dataset.__init__.

## _create_indexes_from_coords {doc}
Maybe create default indexes from a mapping of coordinates.

    Return those indexes and updated coordinates.
    

## _create_indexes_from_coords#assign:index_vars {lead}
this is needed for backward compatibility: when a pandas multi-index
is given as data variable, it is promoted as index / level coordinates
TODO: depreciate this implicit behavior

## assert_valid_explicit_coords {doc}
Validate explicit coordinate names/dims.

    Raise a MergeError if an explicit coord shares a name with a dimension
    but is comprised of arbitrary dimensions.
    

## merge_attrs {doc}
Combine attributes from different variables according to combine_attrs

## merge_attrs#if:not variable_attrs/return {lead}
no attributes to merge

## merge_core {doc}
Core logic for merging labeled objects.

    This is not public API.

    Parameters
    ----------
    objects : list of mapping
        All values must be convertible to labeled arrays.
    compat : {"identical", "equals", "broadcast_equals", "no_conflicts", "override"}, optional
        Compatibility checks to use when merging variables.
    join : {"outer", "inner", "left", "right"}, optional
        How to combine objects with different indexes.
    combine_attrs : {"drop", "identical", "no_conflicts", "drop_conflicts", \
                     "override"} or callable, default: "override"
        How to combine attributes of objects
    priority_arg : int, optional
        Optional argument in `objects` that takes precedence over the others.
    explicit_coords : set, optional
        An explicit list of variables from `objects` that are coordinates.
    indexes : dict, optional
        Dictionary with values given by xarray.Index objects or anything that
        may be cast to pandas.Index objects.
    fill_value : scalar, optional
        Value to use for newly missing values

    Returns
    -------
    variables : dict
        Dictionary of Variable objects.
    coord_names : set
        Set of coordinate names.
    dims : dict
        Dictionary mapping from dimension names to sizes.
    attrs : dict
        Dictionary of attributes

    Raises
    ------
    MergeError if the merge cannot be done successfully.
    

## dataset_merge_method {doc}
Guts of the Dataset.merge method.

## dataset_merge_method#returns {post}
we are locked into supporting overwrite_vars for the Dataset.merge
method due for backwards compatibility
TODO: consider deprecating it?

## dataset_update_method {doc}
Guts of the Dataset.update method.

    This drops a duplicated coordinates from `other` if `other` is not an
    `xarray.Dataset`, e.g., if it's a dict with DataArray values (GH2068,
    GH2180).
    

## dataset_update_method#if:not isinstance(other, Dataset)/for:key, value in other.items()/if:isinstance(value, DataArray)/assign:coord_names {lead}
drop conflicting coordinates
