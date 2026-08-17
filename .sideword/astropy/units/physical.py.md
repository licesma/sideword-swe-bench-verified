---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Defines the physical types that correspond to different units.

## _attrname_physical_mapping {lead}
mapping from attribute-accessible name (no spaces, etc.) to the actual name.

## _physical_type_from_str {doc}

    Return the `PhysicalType` instance associated with the name of a
    physical type.
    

## _physical_type_from_str#if:name == "unknown"/elif:name in _attrname_physical_mapping/return {trail}
convert attribute-accessible

## _replace_temperatures_with_kelvin {doc}

    If a unit contains a temperature unit besides kelvin, then replace
    that unit with kelvin.

    Temperatures cannot be converted directly between K, °F, °C, and
    °Ra, in particular since there would be different conversions for
    T and ΔT.  However, each of these temperatures each represents the
    physical type.  Replacing the different temperature units with
    kelvin allows the physical type to be treated consistently.
    

## _standardize_physical_type_names {doc}

    Convert a string or `set` of strings into a `set` containing
    string representations of physical types.

    The strings provided in ``physical_type_input`` can each contain
    multiple physical types that are separated by a regular slash.
    Underscores are treated as spaces so that variable names could
    be identical to physical type names.
    

## PhysicalType.__getattr__#param:self {post}
TODO: remove this whole method when accessing str attributes from
physical types is no longer supported

## PhysicalType.__getattr__#if:attr == "_physical_type_list" {lead}
short circuit attribute accessed in __str__ to prevent recursion

## PhysicalType.__getattr__#if:hasattr(str(self), attr)/else/call:super().__getattribute__/arg:attr {trail}
to get standard error message

## PhysicalType.__eq__ {doc}

        Return `True` if ``other`` represents a physical type that is
        consistent with the physical type of the `PhysicalType` instance.
        

## PhysicalType._dimensionally_compatible_unit {doc}

        Return a unit that corresponds to the provided argument.

        If a unit is passed in, return that unit.  If a physical type
        (or a `str` with the name of a physical type) is passed in,
        return a unit that corresponds to that physical type.  If the
        number equal to ``1`` is passed in, return a dimensionless unit.
        Otherwise, return `NotImplemented`.
        

## PhysicalType.__array__ {lead}
We need to prevent operations like where a Unit instance left
multiplies a PhysicalType instance from returning a `Quantity`
instance with a PhysicalType as the value.  We can do this by
preventing np.array from casting a PhysicalType instance as
an object array.

## def_physical_type {doc}

    Add a mapping between a unit and the corresponding physical type(s).

    If a physical type already exists for a unit, add new physical type
    names so long as those names are not already in use for other
    physical types.

    Parameters
    ----------
    unit : `~astropy.units.Unit`
        The unit to be represented by the physical type.

    name : `str` or `set` of `str`
        A `str` representing the name of the physical type of the unit,
        or a `set` containing strings that represent one or more names
        of physical types.

    Raises
    ------
    ValueError
        If a physical type name is already in use for another unit, or
        if attempting to name a unit as ``"unknown"``.

    Notes
    -----
    For a list of physical types, see `astropy.units.physical`.
    

## def_physical_type#for:ptype_name in physical_type_names/assign:attr_name {lead}
attribute-accessible name

## <module>#for:unit, physical_type in _units_and_physical_types {lead~1}
------------------------------------------------------------------------------
Script section creating the physical types and the documentation

## <module>#for:unit, physical_type in _units_and_physical_types {lead~2}
define the physical types

## __getattr__ {lead}
For getting the physical types.

## __getattr__ {doc}
Checks for physical types using lazy import.

    This also allows user-defined physical types to be accessible from the
    :mod:`astropy.units.physical` module.
    See `PEP 562 <https://www.python.org/dev/peps/pep-0562/>`_

    Parameters
    ----------
    name : str
        The name of the attribute in this module. If it is already defined,
        then this function is not called.

    Returns
    -------
    ptype : `~astropy.units.physical.PhysicalType`

    Raises
    ------
    AttributeError
        If the ``name`` does not correspond to a physical type
    

## __dir__ {doc}
Return contents directory (__all__ + all physical type names).

## <module>#if:__doc__ is not None {lead}
This generates a docstring addition for this module that describes all of the
standard physical types defined here.
