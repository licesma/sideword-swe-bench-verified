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
Handles the CDS string format for units.

## CDS {doc}

    Support the `Centre de Données astronomiques de Strasbourg
    <http://cds.u-strasbg.fr/>`_ `Standards for Astronomical
    Catalogues 2.0 <http://vizier.u-strasbg.fr/vizier/doc/catstd-3.2.htx>`_
    format, and the `complete set of supported units
    <https://vizier.u-strasbg.fr/viz-bin/Unit>`_.  This format is used
    by VOTable up to version 1.2.
    

## CDS._make_lexer.t_UFLOAT {lead}
NOTE THE ORDERING OF THESE RULES IS IMPORTANT!!
Regular expression rules for simple tokens

## CDS._make_lexer.t_X {trail}
multiplication for factor in front of unit

## CDS._make_lexer.t_DIMENSIONLESS#assign:t.value {lead}
These are separate from t_UNIT since they cannot have a prefactor.

## CDS._make_lexer.t_error {lead}
Error handling rule

## CDS._make_parser {doc}

        The grammar here is based on the description in the `Standards
        for Astronomical Catalogues 2.0
        <http://vizier.u-strasbg.fr/vizier/doc/catstd-3.2.htx>`_, which is not
        terribly precise.  The exact grammar is here is based on the
        YACC grammar in the `unity library
        <https://bitbucket.org/nxg/unity/>`_.
        

## CDS.parse#try {lead}
This is a short circuit for the case where the string
is just a single unit name

## CDS.to_string#assign:unit {lead}
Remove units that aren't known to the format
