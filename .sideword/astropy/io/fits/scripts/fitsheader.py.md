---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

``fitsheader`` is a command line script based on astropy.io.fits for printing
the header(s) of one or more FITS file(s) to the standard output in a human-
readable format.

Example uses of fitsheader:

1. Print the header of all the HDUs of a .fits file::

    $ fitsheader filename.fits

2. Print the header of the third and fifth HDU extension::

    $ fitsheader --extension 3 --extension 5 filename.fits

3. Print the header of a named extension, e.g. select the HDU containing
   keywords EXTNAME='SCI' and EXTVER='2'::

    $ fitsheader --extension "SCI,2" filename.fits

4. Print only specific keywords::

    $ fitsheader --keyword BITPIX --keyword NAXIS filename.fits

5. Print keywords NAXIS, NAXIS1, NAXIS2, etc using a wildcard::

    $ fitsheader --keyword NAXIS* filename.fits

6. Dump the header keywords of all the files in the current directory into a
   machine-readable csv file::

    $ fitsheader --table ascii.csv *.fits > keywords.csv

7. Specify hierarchical keywords with the dotted or spaced notation::

    $ fitsheader --keyword ESO.INS.ID filename.fits
    $ fitsheader --keyword "ESO INS ID" filename.fits

8. Compare the headers of different fits files, following ESO's ``fitsort``
   format::

    $ fitsheader --fitsort --extension 0 --keyword ESO.INS.ID *.fits

9. Same as above, sorting the output along a specified keyword::

    $ fitsheader -f -s DATE-OBS -e 0 -k DATE-OBS -k ESO.INS.ID *.fits

10. Sort first by OBJECT, then DATE-OBS::

    $ fitsheader -f -s OBJECT -s DATE-OBS *.fits

Note that compressed images (HDUs of type
:class:`~astropy.io.fits.CompImageHDU`) really have two headers: a real
BINTABLE header to describe the compressed data, and a fake IMAGE header
representing the image that was compressed. Astropy returns the latter by
default. You must supply the ``--compressed`` option if you require the real
header that describes the compression.

With Astropy installed, please run ``fitsheader --help`` to see the full usage
documentation.


## ExtensionNotFoundException {doc}
Raised if an HDU extension requested by the user does not exist.

## HeaderFormatter {doc}
Class to format the header(s) of a FITS file for display by the
    `fitsheader` tool; essentially a wrapper around a `HDUList` object.

    Example usage:
    fmt = HeaderFormatter('/path/to/file.fits')
    print(fmt.parse(extensions=[0, 3], keywords=['NAXIS', 'BITPIX']))

    Parameters
    ----------
    filename : str
        Path to a single FITS file.
    verbose : bool
        Verbose flag, to show more information about missing extensions,
        keywords, etc.

    Raises
    ------
    OSError
        If `filename` does not exist or cannot be read.
    

## HeaderFormatter.parse {doc}
Returns the FITS file header(s) in a readable format.

        Parameters
        ----------
        extensions : list of int or str, optional
            Format only specific HDU(s), identified by number or name.
            The name can be composed of the "EXTNAME" or "EXTNAME,EXTVER"
            keywords.

        keywords : list of str, optional
            Keywords for which the value(s) should be returned.
            If not specified, then the entire header is returned.

        compressed : bool, optional
            If True, shows the header describing the compression, rather than
            the header obtained after decompression. (Affects FITS files
            containing `CompImageHDU` extensions only.)

        Returns
        -------
        formatted_header : str or astropy.table.Table
            Traditional 80-char wide format in the case of `HeaderFormatter`;
            an Astropy Table object in the case of `TableHeaderFormatter`.
        

## HeaderFormatter.parse#if:extensions is None {lead}
`hdukeys` will hold the keys of the HDUList items to display

## HeaderFormatter.parse#if:extensions is None/assign:hdukeys/arg:len(self._hdulist)/arg:self._hdulist {trail}
Display all by default

## HeaderFormatter.parse#if:extensions is None/else/for:ext in extensions/try/call:hdukeys.append {lead}
HDU may be specified by number

## HeaderFormatter.parse#if:extensions is None/else/for:ext in extensions/try/except:ValueError/assign:parts {lead}
The user can specify "EXTNAME" or "EXTNAME,EXTVER"

## HeaderFormatter.parse#return {lead}
Having established which HDUs the user wants, we now format these:

## HeaderFormatter._parse_internal {doc}
The meat of the formatting; in a separate method to allow overriding.
        

## HeaderFormatter._parse_internal#for:idx, hdu in enumerate(hdukeys)/if:idx > 0 {trail}
Separate HDUs by a blank line

## HeaderFormatter._get_cards {doc}
Returns a list of `astropy.io.fits.card.Card` objects.

        This function will return the desired header cards, taking into
        account the user's preference to see the compressed or uncompressed
        version.

        Parameters
        ----------
        hdukey : int or str
            Key of a single HDU in the HDUList.

        keywords : list of str, optional
            Keywords for which the cards should be returned.

        compressed : bool, optional
            If True, shows the header describing the compression.

        Raises
        ------
        ExtensionNotFoundException
            If the hdukey does not correspond to an extension.
        

## HeaderFormatter._get_cards#try {lead}
First we obtain the desired header

## HeaderFormatter._get_cards#try/if:compressed/assign:header {lead}
In the case of a compressed image, return the header before
decompression (not the default behavior)

## HeaderFormatter._get_cards#if:not keywords {trail}
return all cards

## HeaderFormatter._get_cards#if:not keywords/else {trail}
specific keywords are requested

## HeaderFormatter._get_cards#if:not keywords/else/for:kw in keywords/try/if:isinstance(crd, fits.card.Card) {trail}
Single card

## HeaderFormatter._get_cards#if:not keywords/else/for:kw in keywords/try/if:isinstance(crd, fits.card.Card)/else {trail}
Allow for wildcard access

## HeaderFormatter._get_cards#if:not keywords/else/for:kw in keywords/try/except:KeyError {trail}
Keyword does not exist

## TableHeaderFormatter {doc}
Class to convert the header(s) of a FITS file into a Table object.
    The table returned by the `parse` method will contain four columns:
    filename, hdu, keyword, and value.

    Subclassed from HeaderFormatter, which contains the meat of the formatting.
    

## TableHeaderFormatter._parse_internal {doc}
Method called by the parse method in the parent class.

## print_headers_traditional {doc}
Prints FITS header(s) using the traditional 80-char format.

    Parameters
    ----------
    args : argparse.Namespace
        Arguments passed from the command-line as defined below.
    

## print_headers_traditional#for:idx, filename in enumerate(args.filename) {trail}
support wildcards

## print_headers_traditional#for:idx, filename in enumerate(args.filename)/if:idx > 0 and not args.keyword/call:print {trail}
print a newline between different files

## print_headers_as_table {doc}
Prints FITS header(s) in a machine-readable table format.

    Parameters
    ----------
    args : argparse.Namespace
        Arguments passed from the command-line as defined below.
    

## print_headers_as_table#for:filename in args.filename {lead}
Create a Table object for each file

## print_headers_as_table#for:filename in args.filename {trail}
Support wildcards

## print_headers_as_table#for:filename in args.filename/try/except:OSError/call:log.error/arg:str(e)/arg:e {trail}
file not found or unreadable

## print_headers_as_table#if:len(tables) == 0 {lead}
Concatenate the tables

## print_headers_as_table#call:resulting_table.write {lead}
Print the string representation of the concatenated table

## print_headers_as_comparison {doc}
Prints FITS header(s) with keywords as columns.

    This follows the dfits+fitsort format.

    Parameters
    ----------
    args : argparse.Namespace
        Arguments passed from the command-line as defined below.
    

## print_headers_as_comparison#for:filename in args.filename {lead}
Create a Table object for each file

## print_headers_as_comparison#for:filename in args.filename {trail}
Support wildcards

## print_headers_as_comparison#for:filename in args.filename/try/if:tbl/assign:tbl {lead}
Remove empty keywords

## print_headers_as_comparison#for:filename in args.filename/try/except:OSError/call:log.error/arg:str(e)/arg:e {trail}
file not found or unreadable

## print_headers_as_comparison#if:len(tables) == 0 {lead}
Concatenate the tables

## print_headers_as_comparison#assign:hdus {lead}
If we obtained more than one hdu, merge hdu and keywords columns

## print_headers_as_comparison#assign:final_tables {lead}
Check how many hdus we are processing

## print_headers_as_comparison#if:args.sort {lead}
Sort if requested

## print_headers_as_comparison#call:final_table.pprint {lead}
Reorganise to keyword by columns

## main {doc}
This is the main function called by the `fitsheader` script.

## main#if:args.table is None {lead}
If `--table` was used but no format specified,
then use ascii.fixed_width by default

## main#if:args.sort/if:not args.fitsort/call:sys.exit {lead}
2: Unix error convention for command line syntax

## main#try {lead}
Now print the desired headers

## main#try/except:OSError/pass {lead}
A 'Broken pipe' OSError may occur when stdout is closed prematurely,
eg. when calling `fitsheader file.fits | head`. We let this pass.
