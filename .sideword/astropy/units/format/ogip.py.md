---
style: plain
---

## <module> {lead~1}
Licensed under a 3-clause BSD style license - see LICNSE.rst

## <module> {lead~2}
This module includes files automatically generated from ply (these end in
_lextab.py and _parsetab.py). To generate these files, remove them from this
folder, then build astropy and run the tests in-place:

  python setup.py build_ext --inplace
  pytest astropy/units

You can then commit the changes to the re-generated _lextab.py and
_parsetab.py files.

## <module> {doc}

Handles units in `Office of Guest Investigator Programs (OGIP)
FITS files
<https://heasarc.gsfc.nasa.gov/docs/heasarc/ofwg/docs/general/ogip_93_001/>`__.


## OGIP {doc}

    Support the units in `Office of Guest Investigator Programs (OGIP)
    FITS files
    <https://heasarc.gsfc.nasa.gov/docs/heasarc/ofwg/docs/general/ogip_93_001/>`__.
    

## OGIP._generate_unit_names#assign:Crab {lead}
Create a separate, disconnected unit for the special case of
Crab and mCrab, since OGIP doesn't define their quantities.

## OGIP._generate_unit_names#assign:functions {lead}
Define the function names, so we can parse them, even though
we can't use any of them (other than sqrt) meaningfully for
now.

## OGIP._make_lexer.t_UFLOAT {lead}
NOTE THE ORDERING OF THESE RULES IS IMPORTANT!!
Regular expression rules for simple tokens

## OGIP._make_lexer.t_X {trail}
multiplication for factor in front of unit

## OGIP._make_lexer#assign:t_ignore {lead}
Don't ignore whitespace

## OGIP._make_lexer.t_error {lead}
Error handling rule

## OGIP._make_parser {doc}

        The grammar here is based on the description in the
        `Specification of Physical Units within OGIP FITS files
        <https://heasarc.gsfc.nasa.gov/docs/heasarc/ofwg/docs/general/ogip_93_001/>`__,
        which is not terribly precise.  The exact grammar is here is
        based on the YACC grammar in the `unity library
        <https://bitbucket.org/nxg/unity/>`_.
        

## OGIP._make_parser.p_unit_expression#assign:p1_str {lead}
If we run p[1] in cls._functions, it will try and parse each
item in the list into a unit, which is slow. Since we know that
all the items in the list are strings, we can simply convert
p[1] to a string instead.

## OGIP._make_parser.p_scale_factor#if:math.log10(p[0]) % 1.0 != 0.0 {lead}
Can't use np.log10 here, because p[0] may be a Python long.

## OGIP.parse#try/return {lead}
This is a short circuit for the case where the string is
just a single unit name

## OGIP.to_string#assign:unit {lead}
Remove units that aren't known to the format

## OGIP.to_string#if:isinstance(unit, core.CompositeUnit)/if:math.log10(unit.scale) % 1.0 != 0.0 {lead}
Can't use np.log10 here, because p[0] may be a Python long.

## OGIP._to_decomposed_alternative#assign:unit {lead}
Remove units that aren't known to the format

## OGIP._to_decomposed_alternative#if:isinstance(unit, core.CompositeUnit)/if:math.log10(unit.scale) % 1.0 != 0.0 {lead}
Can't use np.log10 here, because p[0] may be a Python long.
