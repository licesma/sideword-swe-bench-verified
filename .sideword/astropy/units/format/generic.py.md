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
        

## Generic._make_parser.p_function#if:p[1] == 'sqrt'/elif:p[1] in ('mag', 'dB', 'dex')/if:callable(function_unit) {lead}
In Generic, this is callable, but that does not have to
be the case in subclasses (e.g., in VOUnit it is not).

## Generic._do_parse#try/return {lead}
This is a short circuit for the case where the string
is just a single unit name

## Unscaled {doc}

    A format that doesn't display the scale part of the unit, other
    than that, it is identical to the `Generic` format.

    This is used in some error messages where the scale is irrelevant.
    
