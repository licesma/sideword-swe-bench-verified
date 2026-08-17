---
style: numpy
---

## <module>#import:numbers {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## LogUnit {doc}
Logarithmic unit containing a physical one.

    Usually, logarithmic units are instantiated via specific subclasses
    such `~astropy.units.MagUnit`, `~astropy.units.DecibelUnit`, and
    `~astropy.units.DexUnit`.

    Parameters
    ----------
    physical_unit : `~astropy.units.Unit` or `string`
        Unit that is encapsulated within the logarithmic function unit.
        If not given, dimensionless.

    function_unit :  `~astropy.units.Unit` or `string`
        By default, the same as the logarithmic unit set by the subclass.

    

## LogUnit._default_function_unit#decorator:property {lead}
the four essential overrides of FunctionUnitBase

## LogUnit.from_physical {doc}
Transformation from value in physical to value in logarithmic units.
        Used in equivalency.
        

## LogUnit.to_physical {doc}
Transformation from value in logarithmic to value in physical units.
        Used in equivalency.
        

## LogUnit._add_and_adjust_physical_unit {lead~1}
^^^^ the four essential overrides of FunctionUnitBase

## LogUnit._add_and_adjust_physical_unit {lead~2}
add addition and subtraction, which imply multiplication/division of
the underlying physical units

## LogUnit._add_and_adjust_physical_unit {doc}
Add/subtract LogUnit to/from another unit, and adjust physical unit.

        self and other are multiplied by sign_self and sign_other, resp.

        We wish to do:   ±lu_1 + ±lu_2  -> lu_f          (lu=logarithmic unit)
                  and     pu_1^(±1) * pu_2^(±1) -> pu_f  (pu=physical unit)

        Raises
        ------
        UnitsError
            If function units are not equivalent.
        

## LogUnit._add_and_adjust_physical_unit#try {lead}
First, insist on compatible logarithmic type. Here, plain u.mag,
u.dex, and u.dB are OK, i.e., other does not have to be LogUnit
(this will indirectly test whether other is a unit at all).

## LogUnit._add_and_adjust_physical_unit#try/except:AttributeError/return {lead}
if other is not a unit (i.e., does not have _to).

## LogUnit.__add__#return {lead}
Only know how to add to a logarithmic unit with compatible type,
be it a plain one (u.mag, etc.,) or another LogUnit

## LogUnit.__rsub__#return {lead}
here, in normal usage other cannot be LogUnit; only equivalent one
would be u.mag,u.dB,u.dex.  But might as well use common routine.

## MagUnit {doc}
Logarithmic physical units expressed in magnitudes.

    Parameters
    ----------
    physical_unit : `~astropy.units.Unit` or `string`
        Unit that is encapsulated within the magnitude function unit.
        If not given, dimensionless.

    function_unit :  `~astropy.units.Unit` or `string`
        By default, this is ``mag``, but this allows one to use an equivalent
        unit such as ``2 mag``.
    

## DexUnit {doc}
Logarithmic physical units expressed in magnitudes.

    Parameters
    ----------
    physical_unit : `~astropy.units.Unit` or `string`
        Unit that is encapsulated within the magnitude function unit.
        If not given, dimensionless.

    function_unit :  `~astropy.units.Unit` or `string`
        By default, this is ``dex``, but this allows one to use an equivalent
        unit such as ``0.5 dex``.
    

## DexUnit.to_string#if:format == "cds"/if:self.physical_unit == dimensionless_unscaled/return {trail}
by default, would get "[---]".

## DecibelUnit {doc}
Logarithmic physical units expressed in dB.

    Parameters
    ----------
    physical_unit : `~astropy.units.Unit` or `string`
        Unit that is encapsulated within the decibel function unit.
        If not given, dimensionless.

    function_unit :  `~astropy.units.Unit` or `string`
        By default, this is ``dB``, but this allows one to use an equivalent
        unit such as ``2 dB``.
    

## LogQuantity._unit_class {lead}
only override of FunctionQuantity

## LogQuantity.__add__ {lead}
additions that work just for logarithmic units

## LogQuantity.__add__#assign:new_unit {lead}
Add function units, thus multiplying physical units. If no unit is
given, assume dimensionless_unscaled; this will give the appropriate
exception in LogUnit.__add__.

## LogQuantity.__add__#assign:result {lead}
Add actual logarithmic values, rescaling, e.g., dB -> dex.

## LogQuantity.__iadd__#assign:function_view~1 {lead}
Do calculation in-place using _function_view of array.

## LogQuantity.__sub__#assign:new_unit {lead}
Subtract function units, thus dividing physical units.

## LogQuantity.__sub__#assign:result {lead}
Subtract actual logarithmic values, rescaling, e.g., dB -> dex.

## LogQuantity.__rsub__#assign:result~2 {lead}
Ensure the result is in right function unit scale
(with rsub, this does not have to be one's own).

## LogQuantity.__isub__#assign:function_view~1 {lead}
Do calculation in-place using _function_view of array.

## LogQuantity.__mul__#if:isinstance(other, numbers.Number) {lead}
Multiply by a float or a dimensionless quantity

## LogQuantity.__mul__#if:isinstance(other, numbers.Number)/assign:new_physical_unit {lead}
Multiplying a log means putting the factor into the exponent
of the unit

## LogQuantity.__truediv__#if:isinstance(other, numbers.Number) {lead}
Divide by a float or a dimensionless quantity

## LogQuantity.__truediv__#if:isinstance(other, numbers.Number)/assign:new_physical_unit {lead}
Dividing a log means putting the denominator into the exponent
of the unit

## LogQuantity.__pow__#try {lead}
We check if this power is OK by applying it first to the unit.

## LogQuantity.__ilshift__#try~2/except:UnitConversionError/try {lead}
Maybe via equivalencies?  Now we do make a temporary copy.

## LogQuantity.var {lead}
Methods that do not work for function units generally but are OK for
logarithmic units as they imply differences and independence of
physical unit.
