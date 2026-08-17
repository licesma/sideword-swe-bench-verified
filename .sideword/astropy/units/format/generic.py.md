---
style: plain
---

## <module> {lead~1}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {lead~2}
This module includes files automatically generated from ply (these end in
_lextab.py and _parsetab.py). To generate these files, remove them from this
folder, then build astropy and run the tests in-place:

  python setup.py build_ext --inplace
  pytest astropy/units

You can then commit the changes to the re-generated _lextab.py and
_parsetab.py files.

## <module> {doc}

Handles a "generic" string format for units


## Generic {doc}

    A "generic" format.

    The syntax of the format is based directly on the FITS standard,
    but instead of only supporting the units that FITS knows about, it
    supports any unit available in the `astropy.units` namespace.
    

## Generic._make_lexer.t_UFLOAT {lead}
NOTE THE ORDERING OF THESE RULES IS IMPORTANT!!
Regular expression rules for simple tokens

## Generic._make_lexer.t_FUNCNAME {lead}
This needs to be a function so we can force it to happen
before t_UNIT

## Generic._make_lexer.t_error {lead}
Error handling rule

## Generic._make_parser {doc}

        The grammar here is based on the description in the `FITS
        standard
        <http://fits.gsfc.nasa.gov/standard30/fits_standard30aa.pdf>`_,
        Section 4.3, which is not terribly precise.  The exact grammar
        is here is based on the YACC grammar in the `unity library
        <https://bitbucket.org/nxg/unity/>`_.

        This same grammar is used by the `"fits"` and `"vounit"`
        formats, the only difference being the set of available unit
        strings.
        

## Generic._make_parser.p_main#if:isinstance(p[1], tuple)/assign:p[0] {lead}
Unpack possible StructuredUnit inside a tuple, ie.,
ignore any set of very outer parentheses.

## Generic._make_parser.p_structured_subunit#assign:p[0] {lead}
We hide a structured unit enclosed by parentheses inside
a tuple, so that we can easily distinguish units like
"(au, au/day), yr" from "au, au/day, yr".

## Generic._make_parser.p_structured_unit#for:subunit in inputs/if:isinstance(subunit, tuple)/assign:units {lead}
Structured unit that should be its own entry in the
new StructuredUnit (was enclosed in parentheses).

## Generic._make_parser.p_structured_unit#for:subunit in inputs/if:isinstance(subunit, tuple)/elif:isinstance(subunit, StructuredUnit)/assign:units {lead}
Structured unit whose entries should be
individiually added to the new StructuredUnit.

## Generic._make_parser.p_structured_unit#for:subunit in inputs/if:isinstance(subunit, tuple)/else/assign:units {lead}
Regular unit to be added to the StructuredUnit.

## Generic._make_parser.p_function#if:p[1] == "sqrt"/elif:p[1] in ("mag", "dB", "dex")/if:callable(function_unit) {lead}
In Generic, this is callable, but that does not have to
be the case in subclasses (e.g., in VOUnit it is not).

## Generic.parse#if:not isinstance(s, str)/elif:not s.isascii()/assign:s~1 {lead}
common normalization of unicode strings to avoid
having to deal with multiple representations of
the same character. This normalizes to "composed" form
and will e.g. convert OHM SIGN to GREEK CAPITAL LETTER OMEGA

## Generic.parse#if:not isinstance(s, str)/elif:not s.isascii()/assign:s~2 {lead}
Translate some basic unicode items that we'd like to support on
input but are not standard.

## Generic.parse#if:not isinstance(s, str)/elif:not s.isascii()/assign:s~3 {lead}
TODO: might the below be better done in the parser/lexer?
Translate superscripts to parenthesized numbers; this ensures
that mixes of superscripts and regular numbers fail.

## Generic.parse#if:not isinstance(s, str)/elif:not s.isascii()/assign:s~4 {lead}
Translate possible degrees.

## Generic.parse#assign:n_slashes {lead}
Check for excess solidi, but exclude fractional exponents (accepted)

## Generic._do_parse#try/return {lead}
This is a short circuit for the case where the string
is just a single unit name

## Unscaled#decorator:deprecated {lead}
2023-02-18: The statement in the docstring is no longer true, the class is not used
anywhere so can be safely removed in 6.0.

## Unscaled {doc}

    A format that doesn't display the scale part of the unit, other
    than that, it is identical to the `Generic` format.

    This is used in some error messages where the scale is irrelevant.
    
