---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Miscellaneous utilities for `astropy.units`.

None of the functions in the module are meant for use outside of the
package.


## _JUST_BELOW_UNITY {lead}
take float here to ensure comparison with another float is fast
give a little margin since often multiple calculations happened

## _get_first_sentence {doc}

    Get the first sentence from a string and remove any carriage
    returns.
    

## _iter_unit_summary {doc}

    Generates the ``(unit, doc, represents, aliases, prefixes)``
    tuple used to format the unit summary docs in `generate_unit_summary`.
    

## _iter_unit_summary#assign:units {lead}
Get all of the units, and keep track of which ones have SI
prefixes

## _iter_unit_summary#for:key, val in namespace.items()/if:not isinstance(val, core.UnitBase) {lead}
Skip non-unit items

## _iter_unit_summary#for:key, val in namespace.items()/if:key != val.name {lead}
Skip aliases

## _iter_unit_summary#for:key, val in namespace.items()/if:isinstance(val, core.PrefixUnit)/call:has_prefixes.add {lead}
This will return the root unit that is scaled by the prefix
attached to it

## _iter_unit_summary#call:units.sort {lead}
Sort alphabetically, case insensitive

## generate_unit_summary {doc}

    Generates a summary of units from a given namespace.  This is used
    to generate the docstring for the modules that define the actual
    units.

    Parameters
    ----------
    namespace : dict
        A namespace containing units.

    Returns
    -------
    docstring : str
        A docstring containing a summary table of the units.
    

## generate_prefixonly_unit_summary {doc}

    Generates table entries for units in a namespace that are just prefixes
    without the base unit.  Note that this is intended to be used *after*
    `generate_unit_summary` and therefore does not include the table header.

    Parameters
    ----------
    namespace : dict
        A namespace containing units that are prefixes but do *not* have the
        base unit in their namespace.

    Returns
    -------
    docstring : str
        A docstring containing a summary table of the units.
    

## is_effectively_unity#try {lead}
value is *almost* always real, except, e.g., for u.mag**0.5, when
it will be complex.  Use try/except to ensure normal case is fast

## is_effectively_unity#try/except:TypeError {trail}
value is complex

## sanitize_scale#if:np.iscomplex(scale) {trail}
scale is complex

## validate_power {doc}
Convert a power to a floating point value, an integer, or a Fraction.

    If a fractional power can be represented exactly as a floating point
    number, convert it to a float, to make the math much faster; otherwise,
    retain it as a `fractions.Fraction` object to avoid losing precision.
    Conversely, if the value is indistinguishable from a rational number with a
    low-numbered denominator, convert to a Fraction object.

    Parameters
    ----------
    p : float, int, Rational, Fraction
        Power to be converted
    

## validate_power#if:isinstance(p, (numbers.Rational, Fraction))/if:denom == 1/elif:(denom & (denom - 1)) == 0 {lead}
This is bit-twiddling hack to see if the integer is a
power of two

## validate_power#if:isinstance(p, (numbers.Rational, Fraction))/else/if:(p % 1.0) == 0.0/assign:p {lead}
Denominators of 1 can just be integers.

## validate_power#if:isinstance(p, (numbers.Rational, Fraction))/else/if:(p % 1.0) == 0.0/elif:(p * 8.0) % 1.0 == 0.0/pass {lead}
Leave alone if the denominator is exactly 2, 4 or 8, since this
can be perfectly represented as a float, which means subsequent
operations are much faster.

## validate_power#if:isinstance(p, (numbers.Rational, Fraction))/else/if:(p % 1.0) == 0.0/else/for:i in (10, 9, 7, 6) {lead}
Convert floats indistinguishable from a rational to Fraction.
Here, we do not need to test values that are divisors of a higher
number, such as 3, since it is already addressed by 6.

## resolve_fractions {doc}

    If either input is a Fraction, convert the other to a Fraction.
    This ensures that any operation involving a Fraction will use
    rational arithmetic and preserve precision.
    
