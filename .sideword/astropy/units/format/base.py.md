---
style: numpy
---

## <module>#import:. {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Base {doc}

    The abstract base class of all unit formats.
    

## Base.__new__#return {lead}
This __new__ is to make it clear that there is no reason to
instantiate a Formatter--if you try to you'll just get back the
class

## Base.__init_subclass__#if:"name" not in cls.__dict__ {lead}
Keep a registry of all formats.  Key by the class name unless a name
is explicitly set (i.e., one *not* inherited from a superclass).

## Base.format_exponential_notation {doc}

        Formats a value in exponential notation.

        Parameters
        ----------
        val : number
            The value to be formatted

        format_spec : str, optional
            Format used to split up mantissa and exponent

        Returns
        -------
        str
            The value in exponential notation in a this class's format.
        

## Base._format_unit_power {doc}
Format the unit for this format class raised to the given power.

        This is overridden in Latex where the name of the unit can depend on the power
        (e.g., for degrees).
        

## Base.to_string {doc}
Convert a unit to its string representation.

        Implementation for `~astropy.units.UnitBase.to_string`.

        Parameters
        ----------
        unit : |Unit|
            The unit to convert.
        fraction : {False|True|'inline'|'multiline'}, optional
            Options are as follows:

            - `False` : display unit bases with negative powers as they are
              (e.g., ``km s-1``);
            - 'inline' or `True` : use a single-line fraction (e.g., ``km / s``);
            - 'multiline' : use a multiline fraction (available for the
              ``latex``, ``console`` and ``unicode`` formats only; e.g.,
              ``$\\mathrm{\\frac{km}{s}}$``).

        Raises
        ------
        ValueError
            If ``fraction`` is not recognized.
        

## Base.to_string#if:unit.scale == 1 {lead}
First the scale.  Normally unity, in which case we omit
it, but non-unity scale can happen, e.g., in decompositions
like u.Ry.decompose(), which gives "2.17987e-18 kg m2 / s2".

## Base.to_string#if:len(unit.bases) {lead}
Now the unit baes, taking care that dimensionless does not have any
(but can have a scale; e.g., u.percent.decompose() gives "0.01").

## Base.parse {doc}

        Convert a string to a unit object.
        
