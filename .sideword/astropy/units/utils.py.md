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

## sanitize_scale#if:scale.__class__ is float {lead}
Maximum speed for regular case where scale is a float.

## sanitize_scale#if:hasattr(scale, "dtype") {lead}
We cannot have numpy scalars, since they don't autoconvert to
complex if necessary.  They are also slower.

## sanitize_scale#if:scale.imag {lead}
All classes that scale can be (int, float, complex, Fraction)
have an "imag" attribute.

## maybe_simple_fraction {doc}
Fraction very close to x with denominator at most max_denominator.

    The fraction has to be such that fraction/x is unity to within 4 ulp.
    If such a fraction does not exist, returns the float number.

    The algorithm is that of `fractions.Fraction.limit_denominator`, but
    sped up by not creating a fraction to start with.
    

## maybe_simple_fraction#assign:n0, d0 {lead}
Normally, start with 0,1 and 1,0; here we have applied first iteration.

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
    

## validate_power#if:denom is None/assign:p {lead}
This returns either a (simple) Fraction or the same float.

## validate_power#if:denom is None/if:isinstance(p, float) {lead}
If still a float, nothing more to be done.

## validate_power#if:denom is None/assign:denom {lead}
Otherwise, check for simplifications.

## validate_power#if:denom == 1/elif:(denom & (denom - 1)) == 0/assign:p {lead}
Above is a bit-twiddling hack to see if denom is a power of two.
If so, float does not lose precision and will speed things up.

## resolve_fractions {doc}

    If either input is a Fraction, convert the other to a Fraction
    (at least if it does not have a ridiculous denominator).
    This ensures that any operation involving a Fraction will use
    rational arithmetic and preserve precision.
    

## resolve_fractions#assign:a_is_fraction {lead}
We short-circuit on the most common cases of int and float, since
isinstance(a, Fraction) is very slow for any non-Fraction instances.

## quantity_asanyarray#if:not isinstance(a, np.ndarray) and not np.isscalar(a) and any(isinstance(x, Quantity) for x in a)/else/assign:dtype {lead}
skip over some dtype deprecation deprecation.
