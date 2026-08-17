---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

``showtable`` is a command-line script based on ``astropy.io`` and
``astropy.table`` for printing ASCII, FITS, HDF5 or VOTable files(s) to the
standard output.

Example usage of ``showtable``:

1. FITS::

    $ showtable astropy/io/fits/tests/data/table.fits

     target V_mag
    ------- -----
    NGC1001  11.1
    NGC1002  12.3
    NGC1003  15.2

2. ASCII::

    $ showtable astropy/io/ascii/tests/t/simple_csv.csv

     a   b   c
    --- --- ---
      1   2   3
      4   5   6

3. XML::

    $ showtable astropy/io/votable/tests/data/names.xml --max-width 70

               col1             col2     col3  ... col15 col16 col17
               ---              deg      deg   ...  mag   mag   ---
    ------------------------- -------- ------- ... ----- ----- -----
    SSTGLMC G000.0000+00.1611   0.0000  0.1611 ...    --    --    AA



4. Print all the FITS tables in the current directory::

    $ showtable *.fits



## showtable {doc}

    Read a table and print to the standard output.

    Parameters
    ----------
    filename : str
        The path to a FITS file.

    

## showtable#assign:read_kwargs {lead}
these parameters are passed to Table.read if they are specified in the
command-line

## main {doc}
The main function called by the `showtable` script.

## main#assign:pprint_args {lead}
pprint arguments

## main#assign:ascii_args {lead}
ASCII-specific arguments

## main#assign:fits_args {lead}
FITS-specific arguments

## main#assign:hdf5_args {lead}
HDF5-specific arguments

## main#assign:votable_args {lead}
VOTable-specific arguments
