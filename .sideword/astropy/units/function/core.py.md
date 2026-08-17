---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Function Units and Quantities.

## SUPPORTED_FUNCTIONS {lead}
TODO: the following could work if helper changed relative to Quantity:
- spacing should return dimensionless, not same unit
- negative should negate unit too,
- add, subtract, comparisons can work if units added/subtracted

## FunctionUnitBase {lead}
subclassing UnitBase or CompositeUnit was found to be problematic, requiring
a large number of overrides. Hence, define new class.

## FunctionUnitBase {doc}
Abstract base class for function units.

    Function units are functions containing a physical unit, such as dB(mW).
    Most of the arithmetic operations on function units are defined in this
    base class.

    While instantiation is defined, this class should not be used directly.
    Rather, subclasses should be used that override the abstract properties
    `_default_function_unit` and `_quantity_class`, and the abstract methods
    `from_physical`, and `to_physical`.

    Parameters
    ----------
    physical_unit : `~astropy.units.Unit` or `string`
        Unit that is encapsulated within the function unit.
        If not given, dimensionless.

    function_unit :  `~astropy.units.Unit` or `string`
        By default, the same as the function unit set by the subclass.
    

## FunctionUnitBase._default_function_unit#decorator:property {lead}
↓↓↓ the following four need to be set by subclasses
Make this a property so we can ensure subclasses define it.

## FunctionUnitBase._default_function_unit {doc}
Default function unit corresponding to the function.

        This property should be overridden by subclasses, with, e.g.,
        `~astropy.unit.MagUnit` returning `~astropy.unit.mag`.
        

## FunctionUnitBase._quantity_class#decorator:property {lead}
This has to be a property because the function quantity will not be
known at unit definition time, as it gets defined after.

## FunctionUnitBase._quantity_class {doc}
Function quantity class corresponding to this function unit.

        This property should be overridden by subclasses, with, e.g.,
        `~astropy.unit.MagUnit` returning `~astropy.unit.Magnitude`.
        

## FunctionUnitBase.from_physical {doc}
Transformation from value in physical to value in function units.

        This method should be overridden by subclasses.  It is used to
        provide automatic transformations using an equivalency.
        

## FunctionUnitBase.to_physical {doc}
Transformation from value in function to value in physical units.

        This method should be overridden by subclasses.  It is used to
        provide automatic transformations using an equivalency.
        

## FunctionUnitBase.__array_priority__ {lead~1}
↑↑↑ the above four need to be set by subclasses

## FunctionUnitBase.__array_priority__ {lead~2}
have priority over arrays, regular units, and regular quantities

## FunctionUnitBase.__init__#if:function_unit is None/else/assign:function_unit {lead}
any function unit should be equivalent to subclass default

## FunctionUnitBase._copy {doc}
Copy oneself, possibly with a different physical unit.

## FunctionUnitBase.equivalencies {doc}
List of equivalencies between function and physical units.

        Uses the `from_physical` and `to_physical` methods.
        

## FunctionUnitBase.decompose {lead}
↓↓↓ properties/methods required to behave like a unit

## FunctionUnitBase.decompose {doc}
Copy the current unit with the physical unit decomposed.

        For details, see `~astropy.units.UnitBase.decompose`.
        

## FunctionUnitBase.si {doc}
Copy the current function unit with the physical unit in SI.

## FunctionUnitBase.cgs {doc}
Copy the current function unit with the physical unit in CGS.

## FunctionUnitBase._get_physical_type_id {doc}
Get physical type corresponding to physical unit.

## FunctionUnitBase.physical_type {doc}
Return the physical type of the physical unit (e.g., 'length').

## FunctionUnitBase.is_equivalent {doc}

        Returns `True` if this unit is equivalent to ``other``.

        Parameters
        ----------
        other : `~astropy.units.Unit`, string, or tuple
            The unit to convert to. If a tuple of units is specified, this
            method returns true if the unit matches any of those in the tuple.

        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`astropy:unit_equivalencies`.
            This list is in addition to the built-in equivalencies between the
            function unit and the physical one, as well as possible global
            defaults set by, e.g., `~astropy.units.set_enabled_equivalencies`.
            Use `None` to turn off any global equivalencies.

        Returns
        -------
        bool
        

## FunctionUnitBase.to {doc}

        Return the converted values in the specified unit.

        Parameters
        ----------
        other : `~astropy.units.Unit`, `~astropy.units.FunctionUnitBase`, or str
            The unit to convert to.

        value : int, float, or scalar array-like, optional
            Value(s) in the current unit to be converted to the specified unit.
            If not provided, defaults to 1.0.

        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`astropy:unit_equivalencies`.
            This list is in meant to treat only equivalencies between different
            physical units; the built-in equivalency between the function
            unit and the physical one is automatically taken into account.

        Returns
        -------
        values : scalar or array
            Converted value(s). Input value sequences are returned as
            numpy arrays.

        Raises
        ------
        `~astropy.units.UnitsError`
            If units are inconsistent.
        

## FunctionUnitBase.to#if:other is self.physical_unit {lead}
conversion to one's own physical unit should be fastest

## FunctionUnitBase.to#if:self.function_unit.is_equivalent(other_function_unit)/assign:other_physical_unit {lead}
when other is an equivalent function unit:
first convert physical units to other's physical units

## FunctionUnitBase.to#if:self.function_unit.is_equivalent(other_function_unit)/if:self.physical_unit != other_physical_unit/assign:value {lead}
make function unit again, in own system

## FunctionUnitBase.to#if:self.function_unit.is_equivalent(other_function_unit)/return {lead}
convert possible difference in function unit (e.g., dex->dB)

## FunctionUnitBase.to#if:self.function_unit.is_equivalent(other_function_unit)/else/try/return {lead}
when other is not a function unit

## FunctionUnitBase.to#if:self.function_unit.is_equivalent(other_function_unit)/else/try/except:UnitConversionError/if:self.function_unit == Unit("mag")/assign:msg {lead}
One can get to raw magnitudes via math that strips the dimensions off.
Include extra information in the exception to remind users of this.

## FunctionUnitBase.__rlshift__ {doc}
Unit conversion operator ``<<``.

## FunctionUnitBase.__mul__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/if:self.physical_unit == dimensionless_unscaled/return {lead}
If dimensionless, drop back to normal unit and retry.

## FunctionUnitBase.__mul__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/else/try {lead}
Anything not like a unit, try initialising as a function quantity.

## FunctionUnitBase.__truediv__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/if:self.physical_unit == dimensionless_unscaled/return {lead}
If dimensionless, drop back to normal unit and retry.

## FunctionUnitBase.__truediv__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/else/try {lead}
Anything not like a unit, try initialising as a function quantity.

## FunctionUnitBase.__rtruediv__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/if:self.physical_unit == dimensionless_unscaled/return {lead}
If dimensionless, drop back to normal unit and retry.

## FunctionUnitBase.__rtruediv__#if:isinstance(other, (str, UnitBase, FunctionUnitBase))/else/return {lead}
Don't know what to do with anything not like a unit.

## FunctionUnitBase.to_string {doc}

        Output the unit in the given format as a string.

        The physical unit is appended, within parentheses, to the function
        unit, as in "dB(mW)", with both units set using the given format

        Parameters
        ----------
        format : `astropy.units.format.Base` instance or str
            The name of a format or a formatter object.  If not
            provided, defaults to the generic format.
        

## FunctionUnitBase.to_string#if:format.startswith("latex")/assign:self_str {lead}
need to strip leading and trailing "$"

## FunctionUnitBase.to_string#if:format.startswith("latex")/else/if:len(pu_lines) == 1/else/assign:f {lead}
If the physical unit is formatted into a multiline
string, the lines need to be adjusted so that the
functional string is aligned with the fraction line
(second one), and all other lines are indented
accordingly.

## FunctionUnitBase.__format__ {doc}
Try to format units using a formatter.

## FunctionUnitBase.__str__ {doc}
Return string representation for unit.

## FunctionUnitBase.__repr__#if:callable(self.function_unit) {lead}
By default, try to give a representation using `Unit(<string>)`,
with string such that parsing it would give the correct FunctionUnit.

## FunctionUnitBase._repr_latex_ {doc}

        Generate latex representation of unit name.  This is used by
        the IPython notebook to print a unit with a nice layout.

        Returns
        -------
        Latex string
        

## FunctionQuantity {doc}
A representation of a (scaled) function of a number with a unit.

    Function quantities are quantities whose units are functions containing a
    physical unit, such as dB(mW).  Most of the arithmetic operations on
    function quantities are defined in this base class.

    While instantiation is also defined here, this class should not be
    instantiated directly.  Rather, subclasses should be made which have
    ``_unit_class`` pointing back to the corresponding function unit class.

    Parameters
    ----------
    value : number, quantity-like, or sequence thereof
        The numerical value of the function quantity. If a number or
        a `~astropy.units.Quantity` with a function unit, it will be converted
        to ``unit`` and the physical unit will be inferred from ``unit``.
        If a `~astropy.units.Quantity` with just a physical unit, it will
        converted to the function unit, after, if necessary, converting it to
        the physical unit inferred from ``unit``.

    unit : str, `~astropy.units.UnitBase`, or `~astropy.units.FunctionUnitBase`, optional
        For an `~astropy.units.FunctionUnitBase` instance, the
        physical unit will be taken from it; for other input, it will be
        inferred from ``value``. By default, ``unit`` is set by the subclass.

    dtype : `~numpy.dtype`, optional
        The dtype of the resulting Numpy array or scalar that will
        hold the value.  If not provided, it is determined from the input,
        except that any input that cannot represent float (integer and bool)
        is converted to float.

    copy : bool, optional
        If `True` (default), then the value is copied.  Otherwise, a copy will
        only be made if ``__array__`` returns a copy, if value is a nested
        sequence, or if a copy is needed to satisfy an explicitly given
        ``dtype``.  (The `False` option is intended mostly for internal use,
        to speed up initialization where a copy is known to have been made.
        Use with care.)

    order : {'C', 'F', 'A'}, optional
        Specify the order of the array.  As in `~numpy.array`.  Ignored
        if the input does not need to be converted and ``copy=False``.

    subok : bool, optional
        If `False` (default), the returned array will be forced to be of the
        class used.  Otherwise, subclasses will be passed through.

    ndmin : int, optional
        Specifies the minimum number of dimensions that the resulting array
        should have.  Ones will be prepended to the shape as needed to meet
        this requirement.  This parameter is ignored if the input is a
        `~astropy.units.Quantity` and ``copy=False``.

    Raises
    ------
    TypeError
        If the value provided is not a Python numeric type.
    TypeError
        If the unit provided is not a `~astropy.units.FunctionUnitBase`
        or `~astropy.units.Unit` object, or a parseable string unit.
    

## FunctionQuantity.__array_priority__ {lead}
Ensure priority over ndarray, regular Unit & Quantity, and FunctionUnit.

## FunctionQuantity._supported_ufuncs {lead}
Define functions that work on FunctionQuantity.

## FunctionQuantity.__new__#if:unit is not None/assign:unit {lead}
Convert possible string input to a (function) unit.

## FunctionQuantity.__new__#if:not isinstance(unit, FunctionUnitBase)/assign:value_unit {lead}
By default, use value's physical unit.

## FunctionQuantity.__new__#if:not isinstance(unit, FunctionUnitBase)/if:value_unit is None/try {lead}
if iterable, see if first item has a unit
(mixed lists fail in super call below).

## FunctionQuantity.__new__#return {lead}
initialise!

## FunctionQuantity.physical#decorator:property {lead}
↓↓↓ properties not found in Quantity

## FunctionQuantity.physical {doc}
The physical quantity corresponding the function one.

## FunctionQuantity._function_view {doc}
View as Quantity with function unit, dropping the physical unit.

        Use `~astropy.units.quantity.Quantity.value` for just the value.
        

## FunctionQuantity.si#decorator:property {lead}
↓↓↓ methods overridden to change the behavior

## FunctionQuantity.si {doc}
Return a copy with the physical unit in SI units.

## FunctionQuantity.cgs {doc}
Return a copy with the physical unit in CGS units.

## FunctionQuantity.decompose {doc}
Generate a new instance with the physical unit decomposed.

        For details, see `~astropy.units.Quantity.decompose`.
        

## FunctionQuantity.__quantity_subclass__ {lead}
↓↓↓ methods overridden to add additional behavior

## FunctionQuantity._set_unit#if:not isinstance(unit, self._unit_class)/try {lead}
Have to take care of, e.g., (10*u.mag).view(u.Magnitude)

## FunctionQuantity._set_unit#if:not isinstance(unit, self._unit_class)/try/assign:unit {lead}
"or 'nonsense'" ensures `None` breaks, just in case.

## FunctionQuantity.__array_ufunc__#if:function not in self._supported_ufuncs {lead}
TODO: it would be more logical to have this in Quantity already,
instead of in UFUNC_HELPERS, where it cannot be overridden.
And really it should just return NotImplemented, since possibly
another argument might know what to do.

## FunctionQuantity._maybe_new_view {doc}
View as function quantity if the unit is unchanged.

        Used for the case that self.unit.physical_unit is dimensionless,
        where multiplication and division is done using the Quantity
        equivalent, to transform them back to a FunctionQuantity if possible.
        

## FunctionQuantity.__mul__ {lead}
↓↓↓ methods overridden to change behavior

## FunctionQuantity._comparison {doc}
Do a comparison between self and other, raising UnitsError when
        other cannot be converted to self because it has different physical
        unit, and returning NotImplemented when there are other errors.
        

## FunctionQuantity._comparison#try/assign:other_in_own_unit {lead}
will raise a UnitsError if physical units not equivalent

## FunctionQuantity.__lshift__ {doc}
Unit conversion operator `<<`.

## FunctionQuantity._wrap_function {lead}
Ensure Quantity methods are used only if they make sense.

## FunctionQuantity._wrap_function#if:all( arg.unit.physical_unit == dimensionless_unscaled for arg in (self,) + args if (hasattr(arg, "unit") and hasattr(arg.unit, "physical_unit")) ) {lead}
For dimensionless, we can convert to regular quantities.

## FunctionQuantity.max {lead}
Override functions that are supported but do not use _wrap_function
in Quantity.
