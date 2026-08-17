---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Core units classes and functions


## _flatten_units_collection {doc}

    Given a list of sequences, modules or dictionaries of units, or
    single units, return a flat set of all the units found.
    

## _normalize_equivalencies {doc}

    Normalizes equivalencies, ensuring each is a 4-tuple of the form::

    (from_unit, to_unit, forward_func, backward_func)

    Parameters
    ----------
    equivalencies : list of equivalency pairs

    Raises
    ------
    ValueError if an equivalency cannot be interpreted
    

## _UnitRegistry {doc}

    Manages a registry of the enabled units.
    

## _UnitRegistry._equivalencies {lead}
If passed another registry we don't need to rebuild everything.
but because these are mutable types we don't want to create
conflicts so everything needs to be copied.

## _UnitRegistry._by_physical_type {lead}
The physical type is a dictionary containing sets as values.
All of these must be copied otherwise we could alter the old
registry.

## _UnitRegistry.set_enabled_units {doc}

        Sets the units enabled in the unit registry.

        These units are searched when using
        `UnitBase.find_equivalent_units`, for example.

        Parameters
        ----------
        units : list of sequence, dict, or module
            This is a list of things in which units may be found
            (sequences, dicts or modules), or units themselves.  The
            entire set will be "enabled" for searching through by
            methods like `UnitBase.find_equivalent_units` and
            `UnitBase.compose`.
        

## _UnitRegistry.add_enabled_units {doc}

        Adds to the set of units enabled in the unit registry.

        These units are searched when using
        `UnitBase.find_equivalent_units`, for example.

        Parameters
        ----------
        units : list of sequence, dict, or module
            This is a list of things in which units may be found
            (sequences, dicts or modules), or units themselves.  The
            entire set will be added to the "enabled" set for
            searching through by methods like
            `UnitBase.find_equivalent_units` and `UnitBase.compose`.
        

## _UnitRegistry.add_enabled_units#for:unit in units/for:st in unit._names~1 {lead}
Loop through all of the names first, to ensure all of them
are new, then add them all as a single "transaction" below.

## _UnitRegistry.get_units_with_physical_type {doc}

        Get all units in the registry with the same physical type as
        the given unit.

        Parameters
        ----------
        unit : UnitBase instance
        

## _UnitRegistry.set_enabled_equivalencies {doc}

        Sets the equivalencies enabled in the unit registry.

        These equivalencies are used if no explicit equivalencies are given,
        both in unit conversion and in finding equivalent units.

        This is meant in particular for allowing angles to be dimensionless.
        Use with care.

        Parameters
        ----------
        equivalencies : list of tuple
            List of equivalent pairs, e.g., as returned by
            `~astropy.units.equivalencies.dimensionless_angles`.
        

## _UnitRegistry.add_enabled_equivalencies {doc}

        Adds to the set of equivalencies enabled in the unit registry.

        These equivalencies are used if no explicit equivalencies are given,
        both in unit conversion and in finding equivalent units.

        This is meant in particular for allowing angles to be dimensionless.
        Use with care.

        Parameters
        ----------
        equivalencies : list of tuple
            List of equivalent pairs, e.g., as returned by
            `~astropy.units.equivalencies.dimensionless_angles`.
        

## _UnitRegistry.add_enabled_equivalencies#assign:equivalencies {lead}
pre-normalize list to help catch mistakes

## _UnitRegistry.set_enabled_aliases {doc}

        Set aliases for units.

        Parameters
        ----------
        aliases : dict of str, Unit
            The aliases to set. The keys must be the string aliases, and values
            must be the `astropy.units.Unit` that the alias will be mapped to.

        Raises
        ------
        ValueError
            If the alias already defines a different unit.

        

## _UnitRegistry.add_enabled_aliases {doc}

        Add aliases for units.

        Parameters
        ----------
        aliases : dict of str, Unit
            The aliases to add. The keys must be the string aliases, and values
            must be the `astropy.units.Unit` that the alias will be mapped to.

        Raises
        ------
        ValueError
            If the alias already defines a different unit.

        

## set_enabled_units#assign:context {lead}
get a context with a new registry, using equivalencies of the current one

## set_enabled_units#call:get_current_unit_registry().set_enabled_units {lead}
in this new current registry, enable the units requested

## add_enabled_units#assign:context {lead}
get a context with a new registry, which is a copy of the current one

## add_enabled_units#call:get_current_unit_registry().add_enabled_units {lead}
in this new current registry, enable the further units requested

## set_enabled_equivalencies#assign:context {lead}
get a context with a new registry, using all units of the current one

## set_enabled_equivalencies#call:get_current_unit_registry().set_enabled_equivalencies {lead}
in this new current registry, enable the equivalencies requested

## add_enabled_equivalencies {doc}

    Adds to the equivalencies enabled in the unit registry.

    These equivalencies are used if no explicit equivalencies are given,
    both in unit conversion and in finding equivalent units.

    This is meant in particular for allowing angles to be dimensionless.
    Since no equivalencies are enabled by default, generally it is recommended
    to use `set_enabled_equivalencies`.

    Parameters
    ----------
    equivalencies : list of tuple
        list of equivalent pairs, e.g., as returned by
        `~astropy.units.equivalencies.dimensionless_angles`.
    

## add_enabled_equivalencies#assign:context {lead}
get a context with a new registry, which is a copy of the current one

## add_enabled_equivalencies#call:get_current_unit_registry().add_enabled_equivalencies {lead}
in this new current registry, enable the further equivalencies requested

## set_enabled_aliases#assign:context {lead}
get a context with a new registry, which is a copy of the current one

## set_enabled_aliases#call:get_current_unit_registry().set_enabled_aliases {lead}
in this new current registry, enable the further equivalencies requested

## add_enabled_aliases#assign:context {lead}
get a context with a new registry, which is a copy of the current one

## add_enabled_aliases#call:get_current_unit_registry().add_enabled_aliases {lead}
in this new current registry, enable the further equivalencies requested

## UnitsError {doc}

    The base class for unit-specific exceptions.
    

## UnitScaleError {doc}

    Used to catch the errors involving scaled units,
    which are not recognized by FITS format.
    

## UnitConversionError {doc}

    Used specifically for errors related to converting between units or
    interpreting units in terms of other units.
    

## UnitTypeError {doc}

    Used specifically for errors in setting to units not allowed by a class.

    E.g., would be raised if the unit of an `~astropy.coordinates.Angle`
    instances were set to a non-angular unit.
    

## UnitsWarning {doc}

    The base class for unit-specific warnings.
    

## UnitBase {doc}

    Abstract base class for units.

    Most of the arithmetic operations on units are defined in this
    base class.

    Should not be instantiated by users directly.
    

## UnitBase.__array_priority__ {lead}
Make sure that __rmul__ of units gets called over the __mul__ of Numpy
arrays to avoid element-wise multiplication.

## UnitBase.__deepcopy__#return {lead}
This may look odd, but the units conversion will be very
broken after deep-copying if we don't guarantee that a given
physical unit corresponds to only one instance

## UnitBase._repr_latex_ {doc}

        Generate latex representation of unit name.  This is used by
        the IPython notebook to print a unit with a nice layout.

        Returns
        -------
        Latex string
        

## UnitBase.__bytes__ {doc}
Return string representation for unit

## UnitBase.__str__ {doc}
Return string representation for unit

## UnitBase._get_physical_type_id {doc}

        Returns an identifier that uniquely identifies the physical
        type of this unit.  It is comprised of the bases and powers of
        this unit, without the scale.  Since it is hashable, it is
        useful as a dictionary key.
        

## UnitBase._get_physical_type_id#assign:r~2 {lead}
bases and powers are already sorted in a unique way
r.sort()

## UnitBase.names {doc}

        Returns all of the names associated with this unit.
        

## UnitBase.name {doc}

        Returns the canonical (short) name associated with this unit.
        

## UnitBase.aliases {doc}

        Returns the alias (long) names for this unit.
        

## UnitBase.scale {doc}

        Return the scale of the unit.
        

## UnitBase.bases {doc}

        Return the bases of the unit.
        

## UnitBase.powers {doc}

        Return the powers of the unit.
        

## UnitBase.to_string {doc}

        Output the unit in the given format as a string.

        Parameters
        ----------
        format : `astropy.units.format.Base` instance or str
            The name of a format or a formatter object.  If not
            provided, defaults to the generic format.
        

## UnitBase.__format__ {doc}
Try to format units using a formatter.

## UnitBase._normalize_equivalencies {doc}

        Normalizes equivalencies, ensuring each is a 4-tuple of the form::

        (from_unit, to_unit, forward_func, backward_func)

        Parameters
        ----------
        equivalencies : list of equivalency pairs, or None

        Returns
        -------
        A normalized list, including possible global defaults set by, e.g.,
        `set_enabled_equivalencies`, except when `equivalencies`=`None`,
        in which case the returned list is always empty.

        Raises
        ------
        ValueError if an equivalency cannot be interpreted
        

## UnitBase.__truediv__#try/import:.quantity {lead}
Cannot handle this as Unit, re-try as Quantity

## UnitBase.__rtruediv__#try/import:.quantity {lead}
Cannot handle this as Unit.  Here, m cannot be a Quantity,
so we make it into one, fasttracking when it does not have a
unit, for the common case of <array> / <unit>.

## UnitBase.__mul__#try {lead}
Cannot handle this as Unit, re-try as Quantity.

## UnitBase.__rmul__#try {lead}
Cannot handle this as Unit.  Here, m cannot be a Quantity,
so we make it into one, fasttracking when it does not have a unit
for the common case of <array> * <unit>.

## UnitBase.__getstate__#assign:state {lead}
If we get pickled, we should *not* store the memoized hash since
hashes of strings vary between sessions.

## UnitBase.__eq__#if:not isinstance(other, UnitBase) {lead}
Other is unit-like, but the test below requires it is a UnitBase
instance; if it is not, give up (so that other can try).

## UnitBase.is_equivalent {doc}

        Returns `True` if this unit is equivalent to ``other``.

        Parameters
        ----------
        other : `~astropy.units.Unit`, str, or tuple
            The unit to convert to. If a tuple of units is specified, this
            method returns true if the unit matches any of those in the tuple.

        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`astropy:unit_equivalencies`.
            This list is in addition to possible global defaults set by, e.g.,
            `set_enabled_equivalencies`.
            Use `None` to turn off all equivalencies.

        Returns
        -------
        bool
        

## UnitBase._is_equivalent {doc}
Returns `True` if this unit is equivalent to `other`.
        See `is_equivalent`, except that a proper Unit object should be
        given (i.e., no string) and that the equivalency list should be
        normalized using `_normalize_equivalencies`.
        

## UnitBase._is_equivalent#if:self._get_physical_type_id() == other._get_physical_type_id()/elif:len(equivalencies)/for:a, b, forward, backward in equivalencies/if:b is None/try {lead}
after canceling, is what's left convertible
to dimensionless (according to the equivalency)?

## UnitBase._apply_equivalencies {doc}

        Internal function (used from `_get_converter`) to apply
        equivalence pairs.
        

## UnitBase._get_converter {doc}
Get a converter for values in ``self`` to ``other``.

        If no conversion is necessary, returns ``unit_scale_converter``
        (which is used as a check in quantity helpers).

        

## UnitBase._get_converter#try~1 {lead}
First see if it is just a scaling.

## UnitBase._get_converter#try~2 {lead}
if that doesn't work, maybe we can do it with equivalencies?

## UnitBase._get_converter#try~2/except:UnitsError/if:hasattr(other, 'equivalencies') {lead}
Last hope: maybe other knows how to do it?
We assume the equivalencies have the unit itself as first item.
TODO: maybe better for other to have a `_back_converter` method?

## UnitBase._to {doc}

        Returns the scale to the specified unit.

        See `to`, except that a Unit object should be given (i.e., no
        string), and that all defaults are used, i.e., no
        equivalencies and value=1.
        

## UnitBase._to#if:self is other {lead}
There are many cases where we just want to ensure a Quantity is
of a particular unit, without checking whether it's already in
a particular unit.  If we're being asked to convert from a unit
to itself, we can short-circuit all of this.

## UnitBase._to#if:isinstance(other, UnitBase) {lead}
Don't presume decomposition is possible; e.g.,
conversion to function units is through equivalencies.

## UnitBase._to#if:isinstance(other, UnitBase)/if:self_decomposed.powers == other_decomposed.powers and all(self_base is other_base for (self_base, other_base) in zip(self_decomposed.bases, other_decomposed.bases)) {lead}
Check quickly whether equivalent.  This is faster than
`is_equivalent`, because it doesn't generate the entire
physical type list of both units.  In other words it "fails
fast".

## UnitBase.to {doc}

        Return the converted values in the specified unit.

        Parameters
        ----------
        other : unit-like
            The unit to convert to.

        value : int, float, or scalar array-like, optional
            Value(s) in the current unit to be converted to the
            specified unit.  If not provided, defaults to 1.0

        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`astropy:unit_equivalencies`.
            This list is in addition to possible global defaults set by, e.g.,
            `set_enabled_equivalencies`.
            Use `None` to turn off all equivalencies.

        Returns
        -------
        values : scalar or array
            Converted value(s). Input value sequences are returned as
            numpy arrays.

        Raises
        ------
        UnitsError
            If units are inconsistent
        

## UnitBase.in_units {doc}

        Alias for `to` for backward compatibility with pynbody.
        

## UnitBase.decompose {doc}

        Return a unit object composed of only irreducible units.

        Parameters
        ----------
        bases : sequence of UnitBase, optional
            The bases to decompose into.  When not provided,
            decomposes down to any irreducible units.  When provided,
            the decomposed result will only contain the given units.
            This will raises a `UnitsError` if it's not possible
            to do so.

        Returns
        -------
        unit : `~astropy.units.CompositeUnit`
            New object containing only irreducible unit objects.
        

## UnitBase._compose.is_final_result#for:base in unit.bases {lead}
Returns True if this result contains only the expected
units

## UnitBase._compose#if:depth >= max_depth {lead}
Prevent too many levels of recursion
And special case for dimensionless unit

## UnitBase._compose#assign:units {lead}
Make a list including all of the equivalent units

## UnitBase._compose#assign:partial_results {lead}
Store partial results

## UnitBase._compose#if:len(unit.bases) == 0 {lead}
Store final results that reduce to a single unit or pair of
units

## UnitBase._compose#for:tunit in namespace/for:u in units/if:len(tunit_decomposed.bases) == 1 {lead}
If the unit is a base unit, look for an exact match
to one of the bases of the target unit.  If found,
factor by the same power as the target unit's base.
This allows us to factor out fractional powers
without needing to do an exhaustive search.

## UnitBase._compose#for:final_result in final_results {lead}
Do we have any minimal results?

## UnitBase._compose#assign:results {lead}
...we have to recurse and try to further compose

## UnitBase.compose {doc}

        Return the simplest possible composite unit(s) that represent
        the given unit.  Since there may be multiple equally simple
        compositions of the unit, a list of units is always returned.

        Parameters
        ----------
        equivalencies : list of tuple
            A list of equivalence pairs to also list.  See
            :ref:`astropy:unit_equivalencies`.
            This list is in addition to possible global defaults set by, e.g.,
            `set_enabled_equivalencies`.
            Use `None` to turn off all equivalencies.

        units : set of `~astropy.units.Unit`, optional
            If not provided, any known units may be used to compose
            into.  Otherwise, ``units`` is a dict, module or sequence
            containing the units to compose into.

        max_depth : int, optional
            The maximum recursion depth to use when composing into
            composite units.

        include_prefix_units : bool, optional
            When `True`, include prefixed units in the result.
            Default is `True` if a sequence is passed in to ``units``,
            `False` otherwise.

        Returns
        -------
        units : list of `CompositeUnit`
            A list of candidate compositions.  These will all be
            equally simple, but it may not be possible to
            automatically determine which of the candidates are
            better.
        

## UnitBase.compose#if:include_prefix_units is None {lead}
if units parameter is specified and is a sequence (list|tuple),
include_prefix_units is turned on by default.  Ex: units=[u.kpc]

## UnitBase.compose#assign:equivalencies {lead}
Pre-normalize the equivalencies list

## UnitBase.compose.has_bases_in_common {lead}
The namespace of units to compose into should be filtered to
only include units with bases in common with self, otherwise
they can't possibly provide useful results.  Having too many
destination units greatly increases the search space.

## UnitBase.compose.sort_results#assign:results {lead}
Sort the results so the simplest ones appear first.
Simplest is defined as "the minimum sum of absolute
powers" (i.e. the fewest bases), and preference should
be given to results where the sum of powers is positive
and the scale is exactly equal to 1.0

## UnitBase.to_system {doc}

        Converts this unit into ones belonging to the given system.
        Since more than one result may be possible, a list is always
        returned.

        Parameters
        ----------
        system : module
            The module that defines the unit system.  Commonly used
            ones include `astropy.units.si` and `astropy.units.cgs`.

            To use your own module it must contain unit objects and a
            sequence member named ``bases`` containing the base units of
            the system.

        Returns
        -------
        units : list of `CompositeUnit`
            The list is ranked so that units containing only the base
            units of that system will appear first.
        

## UnitBase.to_system.score#assign:compose_bases {lead}
In case that compose._bases has no elements we return
'np.inf' as 'score value'.  It does not really matter which
number we would return. This case occurs for instance for
dimensionless quantities:

## UnitBase.si {doc}

        Returns a copy of the current `Unit` instance in SI units.
        

## UnitBase.cgs {doc}

        Returns a copy of the current `Unit` instance with CGS units.
        

## UnitBase._get_units_with_same_physical_type {doc}

        Return a list of registered units with the same physical type
        as this unit.

        This function is used by Quantity to add its built-in
        conversions to equivalent units.

        This is a private method, since end users should be encouraged
        to use the more powerful `compose` and `find_equivalent_units`
        methods (which use this under the hood).

        Parameters
        ----------
        equivalencies : list of tuple
            A list of equivalence pairs to also pull options from.
            See :ref:`astropy:unit_equivalencies`.  It must already be
            normalized using `_normalize_equivalencies`.
        

## UnitBase.EquivalentUnitsList {doc}

        A class to handle pretty-printing the result of
        `find_equivalent_units`.
        

## UnitBase.EquivalentUnitsList.ROW_LEN {trail}
len(HEADING_NAMES), but hard-code since it is constant

## UnitBase.EquivalentUnitsList._repr_html_ {doc}

            Outputs a HTML table representation within Jupyter notebooks.
            

## UnitBase.EquivalentUnitsList._repr_html_#if:len(self) == 0/else/assign:blank_table {lead}
HTML tags to use to compose the table in HTML

## UnitBase.EquivalentUnitsList._repr_html_#if:len(self) == 0/else/assign:heading_row {lead}
The HTML will be rendered & the table is simple, so don't
bother to include newlines & indentation for the HTML code.

## UnitBase.EquivalentUnitsList._process_equivalent_units {doc}

            Extract attributes, and sort, the equivalent units pre-formatting.
            

## UnitBase.find_equivalent_units {doc}

        Return a list of all the units that are the same type as ``self``.

        Parameters
        ----------
        equivalencies : list of tuple
            A list of equivalence pairs to also list.  See
            :ref:`astropy:unit_equivalencies`.
            Any list given, including an empty one, supersedes global defaults
            that may be in effect (as set by `set_enabled_equivalencies`)

        units : set of `~astropy.units.Unit`, optional
            If not provided, all defined units will be searched for
            equivalencies.  Otherwise, may be a dict, module or
            sequence containing the units to search for equivalencies.

        include_prefix_units : bool, optional
            When `True`, include prefixed units in the result.
            Default is `False`.

        Returns
        -------
        units : list of `UnitBase`
            A list of unit objects that match ``u``.  A subclass of
            `list` (``EquivalentUnitsList``) is returned that
            pretty-prints the list of units when output.
        

## UnitBase.is_unity {doc}

        Returns `True` if the unit is unscaled and dimensionless.
        

## NamedUnit {doc}

    The base class of units that have a name.

    Parameters
    ----------
    st : str, list of str, 2-tuple
        The name of the unit.  If a list of strings, the first element
        is the canonical (short) name, and the rest of the elements
        are aliases.  If a tuple of lists, the first element is a list
        of short names, and the second element is a list of long
        names; all but the first short name are considered "aliases".
        Each name *should* be a valid Python identifier to make it
        easy to access, but this is not required.

    namespace : dict, optional
        When provided, inject the unit, and all of its aliases, in the
        given namespace dictionary.  If a unit by the same name is
        already in the namespace, a ValueError is raised.

    doc : str, optional
        A docstring describing the unit.

    format : dict, optional
        A mapping to format-specific representations of this unit.
        For example, for the ``Ohm`` unit, it might be nice to have it
        displayed as ``\\Omega`` by the ``latex`` formatter.  In that
        case, `format` argument should be set to::

            {'latex': r'\\Omega'}

    Raises
    ------
    ValueError
        If any of the given unit names are already in the registry.

    ValueError
        If any of the given unit names are not valid Python tokens.
    

## NamedUnit._generate_doc {doc}

        Generate a docstring for the unit if the user didn't supply
        one.  This is only used from the constructor and may be
        overridden in subclasses.
        

## NamedUnit.get_format_name {doc}

        Get a name for this unit that is specific to a particular
        format.

        Uses the dictionary passed into the `format` kwarg in the
        constructor.

        Parameters
        ----------
        format : str
            The name of the format

        Returns
        -------
        name : str
            The name of the unit for the given format.
        

## NamedUnit.names {doc}

        Returns all of the names associated with this unit.
        

## NamedUnit.name {doc}

        Returns the canonical (short) name associated with this unit.
        

## NamedUnit.aliases {doc}

        Returns the alias (long) names for this unit.
        

## NamedUnit.short_names {doc}

        Returns all of the short names associated with this unit.
        

## NamedUnit.long_names {doc}

        Returns all of the long names associated with this unit.
        

## NamedUnit._inject {doc}

        Injects the unit, and all of its aliases, in the given
        namespace dictionary.
        

## NamedUnit._inject#for:name in self._names~1 {lead}
Loop through all of the names first, to ensure all of them
are new, then add them all as a single "transaction" below.

## _recreate_irreducible_unit {doc}

    This is used to reconstruct units when passed around by
    multiprocessing.
    

## _recreate_irreducible_unit#if:names[0] in registry/return {lead}
If in local registry return that object.

## _recreate_irreducible_unit#if:names[0] in registry/else/assign:unit {lead}
otherwise, recreate the unit.

## _recreate_irreducible_unit#if:names[0] in registry/else/if:registered/call:get_current_unit_registry().add_enabled_units {lead}
If not in local registry but registered in origin registry,
enable unit in local registry.

## IrreducibleUnit {doc}

    Irreducible units are the units that all other units are defined
    in terms of.

    Examples are meters, seconds, kilograms, amperes, etc.  There is
    only once instance of such a unit per type.
    

## IrreducibleUnit.__reduce__#assign:registry {lead}
When IrreducibleUnit objects are passed to other processes
over multiprocessing, they need to be recreated to be the
ones already in the subprocesses' namespace, not new
objects, or they will be considered "unconvertible".
Therefore, we have a custom pickler/unpickler that
understands how to recreate the Unit on the other side.

## IrreducibleUnit.represents {doc}
The unit that this named unit represents.

        For an irreducible unit, that is always itself.
        

## UnrecognizedUnit {doc}

    A unit that did not parse correctly.  This allows for
    round-tripping it as a string, but no unit operations actually work
    on it.

    Parameters
    ----------
    st : str
        The name of the unit.
    

## UnrecognizedUnit.__reduce__ {lead}
For UnrecognizedUnits, we want to use "standard" Python
pickling, not the special case that is used for
IrreducibleUnits.

## _UnitMetaClass {doc}

    This metaclass exists because the Unit constructor should
    sometimes return instances that already exist.  This "overrides"
    the constructor before the new instance is actually created, so we
    can return an existing one.
    

## _UnitMetaClass.__call__#if:hasattr(s, '_get_physical_type_id') {lead}
Short-circuit if we're already a unit

## _UnitMetaClass.__call__#import:.quantity {lead}
turn possible Quantity input for s or represents into a Unit

## _UnitMetaClass.__call__#if:isinstance(represents, UnitBase) {lead}
now decide what we really need to do; define derived Unit?

## _UnitMetaClass.__call__#if:isinstance(represents, UnitBase)/return {lead}
This has the effect of calling the real __new__ and
__init__ on the Unit class.

## _UnitMetaClass.__call__#if:isinstance(s, UnitBase) {lead}
or interpret a Quantity (now became unit), string or number?

## _UnitMetaClass.__call__#if:isinstance(s, UnitBase)/elif:isinstance(s, (bytes, str))/if:len(s.strip()) == 0/return {lead}
Return the NULL unit

## _UnitMetaClass.__call__#if:isinstance(s, UnitBase)/elif:isinstance(s, (bytes, str))/try/except:Exception/if:parse_strict == 'silent'/else/if:f is not unit_format.Generic {lead}
Deliberately not issubclass here. Subclasses
should use their name.

## Unit {doc}

    The main unit class.

    There are a number of different ways to construct a Unit, but
    always returns a `UnitBase` instance.  If the arguments refer to
    an already-existing unit, that existing unit instance is returned,
    rather than a new one.

    - From a string::

        Unit(s, format=None, parse_strict='silent')

      Construct from a string representing a (possibly compound) unit.

      The optional `format` keyword argument specifies the format the
      string is in, by default ``"generic"``.  For a description of
      the available formats, see `astropy.units.format`.

      The optional ``parse_strict`` keyword controls what happens when an
      unrecognized unit string is passed in.  It may be one of the following:

         - ``'raise'``: (default) raise a ValueError exception.

         - ``'warn'``: emit a Warning, and return an
           `UnrecognizedUnit` instance.

         - ``'silent'``: return an `UnrecognizedUnit` instance.

    - From a number::

        Unit(number)

      Creates a dimensionless unit.

    - From a `UnitBase` instance::

        Unit(unit)

      Returns the given unit unchanged.

    - From no arguments::

        Unit()

      Returns the dimensionless unit.

    - The last form, which creates a new `Unit` is described in detail
      below.

    See also: https://docs.astropy.org/en/stable/units/

    Parameters
    ----------
    st : str or list of str
        The name of the unit.  If a list, the first element is the
        canonical (short) name, and the rest of the elements are
        aliases.

    represents : UnitBase instance
        The unit that this named unit represents.

    doc : str, optional
        A docstring describing the unit.

    format : dict, optional
        A mapping to format-specific representations of this unit.
        For example, for the ``Ohm`` unit, it might be nice to have it
        displayed as ``\\Omega`` by the ``latex`` formatter.  In that
        case, `format` argument should be set to::

            {'latex': r'\\Omega'}

    namespace : dict, optional
        When provided, inject the unit (and all of its aliases) into
        the given namespace.

    Raises
    ------
    ValueError
        If any of the given unit names are already in the registry.

    ValueError
        If any of the given unit names are not valid Python tokens.
    

## Unit.represents {doc}
The unit that this named unit represents.

## Unit._from_physical_type_id#assign:bases {lead}
get string bases and powers from the ID tuple

## PrefixUnit {doc}

    A unit that is simply a SI-prefixed version of another unit.

    For example, ``mm`` is a `PrefixUnit` of ``.001 * m``.

    The constructor is the same as for `Unit`.
    

## CompositeUnit {doc}

    Create a composite unit using expressions of previously defined
    units.

    Direct use of this class is not recommended. Instead use the
    factory function `Unit` and arithmetic operators to compose
    units.

    Parameters
    ----------
    scale : number
        A scaling factor for the unit.

    bases : sequence of `UnitBase`
        A sequence of units this unit is composed of.

    powers : sequence of numbers
        A sequence of powers (in parallel with ``bases``) for each
        of the base units.
    

## CompositeUnit.__init__#if:_error_check {lead}
There are many cases internal to astropy.units where we
already know that all the bases are Unit objects, and the
powers have been validated.  In those cases, we can skip the
error checking for performance reasons.  When the private
kwarg `_error_check` is False, the error checking is turned
off.

## CompositeUnit.__init__#if:not decompose and len(bases) == 1 and powers[0] >= 0/assign:unit {lead}
Short-cut; with one unit there's nothing to expand and gather,
as that has happened already when creating the unit.  But do only
positive powers, since for negative powers we need to re-sort.

## CompositeUnit.__init__#if:not decompose and len(bases) == 1 and powers[0] >= 0/else/assign:self._scale {lead}
Regular case: use inputs as preliminary scale, bases, and powers,
then "expand and gather" identical bases, sanitize the scale, &c.

## CompositeUnit.scale {doc}

        Return the scale of the composite unit.
        

## CompositeUnit.bases {doc}

        Return the bases of the composite unit.
        

## CompositeUnit.powers {doc}

        Return the powers of the composite unit.
        

## CompositeUnit.__copy__ {doc}

        For compatibility with python copy module.
        

## _add_prefixes {doc}

    Set up all of the standard metric prefixes for a unit.  This
    function should not be used directly, but instead use the
    `prefixes` kwarg on `def_unit`.

    Parameters
    ----------
    excludes : list of str, optional
        Any prefixes to exclude from creation to avoid namespace
        collisions.

    namespace : dict, optional
        When provided, inject the unit (and all of its aliases) into
        the given namespace dictionary.

    prefixes : list, optional
        When provided, it is a list of prefix definitions of the form:

            (short_names, long_tables, factor)
    

## _add_prefixes#for:short, full, factor in prefixes/for:prefix in short/for:alias in u.short_names/if:prefix == 'u' {lead}
This is a hack to use Greek mu as a prefix
for some formatters.

## def_unit {doc}

    Factory function for defining new units.

    Parameters
    ----------
    s : str or list of str
        The name of the unit.  If a list, the first element is the
        canonical (short) name, and the rest of the elements are
        aliases.

    represents : UnitBase instance, optional
        The unit that this named unit represents.  If not provided,
        a new `IrreducibleUnit` is created.

    doc : str, optional
        A docstring describing the unit.

    format : dict, optional
        A mapping to format-specific representations of this unit.
        For example, for the ``Ohm`` unit, it might be nice to
        have it displayed as ``\\Omega`` by the ``latex``
        formatter.  In that case, `format` argument should be set
        to::

            {'latex': r'\\Omega'}

    prefixes : bool or list, optional
        When `True`, generate all of the SI prefixed versions of the
        unit as well.  For example, for a given unit ``m``, will
        generate ``mm``, ``cm``, ``km``, etc.  When a list, it is a list of
        prefix definitions of the form:

            (short_names, long_tables, factor)

        Default is `False`.  This function always returns the base
        unit object, even if multiple scaled versions of the unit were
        created.

    exclude_prefixes : list of str, optional
        If any of the SI prefixes need to be excluded, they may be
        listed here.  For example, ``Pa`` can be interpreted either as
        "petaannum" or "Pascal".  Therefore, when defining the
        prefixes for ``a``, ``exclude_prefixes`` should be set to
        ``["P"]``.

    namespace : dict, optional
        When provided, inject the unit (and all of its aliases and
        prefixes), into the given namespace dictionary.

    Returns
    -------
    unit : `~astropy.units.UnitBase`
        The newly-defined unit, or a matching unit that was already
        defined.
    

## _condition_arg {doc}

    Validate value is acceptable for conversion purposes.

    Will convert into an array if not a scalar, and can be converted
    into an array

    Parameters
    ----------
    value : int or float value, or sequence of such values

    Returns
    -------
    Scalar value or numpy array

    Raises
    ------
    ValueError
        If value is not as expected
    

## unit_scale_converter {doc}
Function that just multiplies the value by unity.

    This is a separate function so it can be recognized and
    discarded in unit conversion.
    

## one {lead}
Abbreviation of the above, see #1980

## <module>#assign:unit_format.fits.UnitScaleError {lead}
Maintain error in old location for backward compatibility
TODO: Is this still needed? Should there be a deprecation warning?
