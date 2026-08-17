---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines structured units and quantities.


## <module>#import:__future__/item:annotations {trail}
For python < 3.10

## <module>#import:operator {lead}
Standard library

## _names_from_dtype {doc}
Recursively extract field names from a dtype.

## _normalize_names {doc}
Recursively normalize, inferring upper level names for unadorned tuples.

    Generally, we want the field names to be organized like dtypes, as in
    ``(['pv', ('p', 'v')], 't')``.  But we automatically infer upper
    field names if the list is absent from items like ``(('p', 'v'), 't')``,
    by concatenating the names inside the tuple.
    

## StructuredUnit.__new__#if:not isinstance(units, tuple)/if:isinstance(units, StructuredUnit)/if:names is None or units.field_names == names {lead}
Avoid constructing a new StructuredUnit if no field names
are given, or if all field names are the same already anyway.

## StructuredUnit.__new__#if:not isinstance(units, tuple)/if:isinstance(units, StructuredUnit)/assign:units {lead}
Otherwise, turn (the upper level) into a tuple, for renaming.

## StructuredUnit.__new__#if:not isinstance(units, tuple)/if:isinstance(units, StructuredUnit)/else/assign:units {lead}
Single regular unit: make a tuple for iteration below.

## StructuredUnit.__new__#for:unit, name in zip(units, names)/if:isinstance(name, list)/assign:unit {lead}
For list, the first item is the name of our level,
and the second another tuple of names, i.e., we recurse.

## StructuredUnit.__new__#for:unit, name in zip(units, names)/if:isinstance(name, list)/else/assign:unit {lead}
We are at the lowest level.  Check unit.

## StructuredUnit._units {lead}
Decay array to void so we can access by field name and number.

## StructuredUnit.__getnewargs__ {doc}
When de-serializing, e.g. pickle, start with a blank structure.

## StructuredUnit.field_names {doc}
Possibly nested tuple of the field names of the parts.

## StructuredUnit.__len__ {lead}
Allow StructuredUnit to be treated as an (ordered) mapping.

## StructuredUnit.__getitem__#return {lead}
Since we are based on np.void, indexing by field number works too.

## StructuredUnit._recursively_apply {lead}
Helpers for methods below.

## StructuredUnit._recursively_apply {doc}
Apply func recursively.

        Parameters
        ----------
        func : callable
            Function to apply to all parts of the structured unit,
            recursing as needed.
        cls : type, optional
            If given, should be a subclass of `~numpy.void`. By default,
            will return a new `~astropy.units.StructuredUnit` instance.
        

## StructuredUnit._recursively_apply#assign:results {lead}
Once not NUMPY_LT_1_23: results = np.void(applied, self._units.dtype).

## StructuredUnit._recursively_apply#assign:result {lead}
Short-cut; no need to interpret field names, etc.

## StructuredUnit._recursively_get_dtype {doc}
Get structured dtype according to value, using our field names.

        This is useful since ``np.array(value)`` would treat tuples as lower
        levels of the array, rather than as elements of a structured array.
        The routine does presume that the type of the first tuple is
        representative of the rest.  Used in ``_get_converter``.

        For the special value of ``UNITY``, all fields are assumed to be 1.0,
        and hence this will return an all-float dtype.

        

## StructuredUnit._recursively_get_dtype#for:(name, unit), part in zip(self.items(), value)/if:isinstance(unit, StructuredUnit)/else/assign:part {lead}
Got a part associated with a regular unit. Gets its dtype.
Like for Quantity, we cast integers to float.

## StructuredUnit.si {doc}
The `StructuredUnit` instance in SI units.

## StructuredUnit.cgs {doc}
The `StructuredUnit` instance in cgs units.

## StructuredUnit._get_physical_type_id {lead}
Needed to pass through Unit initializer, so might as well use it.

## StructuredUnit.physical_type {doc}
Physical types of all the fields.

## StructuredUnit.decompose {doc}
The `StructuredUnit` composed of only irreducible units.

        Parameters
        ----------
        bases : sequence of `~astropy.units.UnitBase`, optional
            The bases to decompose into.  When not provided,
            decomposes down to any irreducible units.  When provided,
            the decomposed result will only contain the given units.
            This will raises a `UnitsError` if it's not possible
            to do so.

        Returns
        -------
        `~astropy.units.StructuredUnit`
            With the unit for each field containing only irreducible units.
        

## StructuredUnit.is_equivalent {doc}
`True` if all fields are equivalent to the other's fields.

        Parameters
        ----------
        other : `~astropy.units.StructuredUnit`
            The structured unit to compare with, or what can initialize one.
        equivalencies : list of tuple, optional
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`unit_equivalencies`.
            The list will be applied to all fields.

        Returns
        -------
        bool
        

## StructuredUnit._get_converter.converter#return {lead}
Index with empty tuple to decay array scalars to numpy void.

## StructuredUnit.to {doc}
Return values converted to the specified unit.

        Parameters
        ----------
        other : `~astropy.units.StructuredUnit`
            The unit to convert to.  If necessary, will be converted to
            a `~astropy.units.StructuredUnit` using the dtype of ``value``.
        value : array-like, optional
            Value(s) in the current unit to be converted to the
            specified unit.  If a sequence, the first element must have
            entries of the correct type to represent all elements (i.e.,
            not have, e.g., a ``float`` where other elements have ``complex``).
            If not given, assumed to have 1. in all fields.
        equivalencies : list of tuple, optional
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`unit_equivalencies`.
            This list is in addition to possible global defaults set by, e.g.,
            `set_enabled_equivalencies`.
            Use `None` to turn off all equivalencies.

        Returns
        -------
        values : scalar or array
            Converted value(s).

        Raises
        ------
        UnitsError
            If units are inconsistent
        

## StructuredUnit.to#if:value is np._NoValue/assign:value {lead}
We do not have UNITY as a default, since then the docstring
would list 1.0 as default, yet one could not pass that in.

## StructuredUnit.to_string {doc}
Output the unit in the given format as a string.

        Units are separated by commas.

        Parameters
        ----------
        format : `astropy.units.format.Base` instance or str
            The name of a format or a formatter object.  If not
            provided, defaults to the generic format.

        Notes
        -----
        Structured units can be written to all formats, but can be
        re-read only with 'generic'.

        

## StructuredUnit.to_string#if:format.startswith("latex")/assign:parts {lead}
Strip $ from parts and add them on the outside.

## StructuredUnit.__mul__#try {lead}
Anything not like a unit, try initialising as a structured quantity.

## Structure {doc}
Single element structure for physical type IDs, etc.

    Behaves like a `~numpy.void` and thus mostly like a tuple which can also
    be indexed with field names, but overrides ``__eq__`` and ``__ne__`` to
    compare only the contents, not the field names.  Furthermore, this way no
    `FutureWarning` about comparisons is given.

    

## Structure.__eq__ {lead}
Note that it is important for physical type IDs to not be stored in a
tuple, since then the physical types would be treated as alternatives in
:meth:`~astropy.units.UnitBase.is_equivalent`.  (Of course, in that
case, they could also not be indexed by name.)

## _structured_unit_like_dtype {doc}
Make a `StructuredUnit` of one unit, with the structure of a `numpy.dtype`.

    Parameters
    ----------
    unit : UnitBase
        The unit that will be filled into the structure.
    dtype : `numpy.dtype`
        The structure for the StructuredUnit.

    Returns
    -------
    StructuredUnit
    

## _structured_unit_like_dtype#if:isinstance(unit, StructuredUnit)/return {lead}
If unit is structured, it should match the dtype. This function is
only used in Quantity, which performs this check, so it's fine to
return as is.

## _structured_unit_like_dtype#assign:units {lead}
Make a structured unit
