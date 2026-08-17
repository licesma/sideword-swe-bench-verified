---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
 sextractor.py:
  Classes to read SExtractor table format

Built on daophot.py:
:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## SExtractorHeader {doc}
Read the header from a file produced by SExtractor.

## SExtractorHeader.comment {trail}
Find lines that don't have "# digit"

## SExtractorHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines`` for a SExtractor
        header.  The SExtractor header is specialized so that we just copy the entire BaseHeader
        get_cols routine and modify as needed.

        Parameters
        ----------
        lines : list
            List of table lines

        

## SExtractorHeader.get_cols#assign:columns {lead}
This assumes that the columns are listed in order, one per line with a
header comment string of the format: "# 1 ID short description [unit]"
However, some may be missing and must be inferred from skipped column numbers

## SExtractorHeader.get_cols#assign:re_name_def {lead}
E.g. '# 1 ID identification number' (without units) or '# 2 MAGERR magnitude of error [mag]'
Updated along with issue #4603, for more robust parsing of unit

## SExtractorHeader.get_cols#for:line in lines/if:not line.startswith('#')/assign:dataline {trail}
save for later to infer the actual number of columns

## SExtractorHeader.get_cols#for:line in lines/if:not line.startswith('#')/break {trail}
End of header lines

## SExtractorHeader.get_cols#for:line in lines/if:not line.startswith('#')/else/if:match/assign:colunit/arg:'colunit' {trail}
If no units are given, colunit = None

## SExtractorHeader.get_cols#assign:colnumbers~1 {lead}
Handle skipped column numbers

## SExtractorHeader.get_cols#if:dataline is not None {lead}
Handle the case where the last column is array-like by append a pseudo column
If there are more data columns than the largest column number
then add a pseudo-column that will be dropped later.  This allows
the array column logic below to work in all cases.

## SExtractorHeader.get_cols#if:dataline is not None/else/assign:n_data_cols {trail}
handles no data, where we have to rely on the last column number

## SExtractorHeader.get_cols#assign:columns[n_data_cols + 1] {lead}
sextractor column number start at 1.

## SExtractorHeader.get_cols#if:len(columns) > 1 {trail}
only fill in skipped columns when there is genuine column initially

## SExtractorHeader.get_cols#assign:colnumbers~2 {lead}
Add the columns in order to self.names

## SExtractorHeader.get_cols#assign:colnumbers~2/arg:columns {trail}
drop the pseudo column

## SExtractor {doc}
Read a SExtractor file.
       SExtractor is a package for faint-galaxy photometry.
       Bertin & Arnouts 1996, A&A Supp. 317, 393.
       http://www.astromatic.net/software/sextractor

    Example::

      # 1 NUMBER
      # 2 ALPHA_J2000
      # 3 DELTA_J2000
      # 4 FLUX_RADIUS
      # 7 MAG_AUTO [mag]
      # 8 X2_IMAGE Variance along x [pixel**2]
      # 9 X_MAMA Barycenter position along MAMA x axis [m**(-6)]
      # 10 MU_MAX Peak surface brightness above background [mag * arcsec**(-2)]
      1 32.23222 10.1211 0.8 1.2 1.4 18.1 1000.0 0.00304 -3.498
      2 38.12321 -88.1321 2.2 2.4 3.1 17.0 1500.0 0.00908 1.401

    Note the skipped numbers since flux_radius has 3 columns.  The three FLUX_RADIUS
    columns will be named FLUX_RADIUS, FLUX_RADIUS_1, FLUX_RADIUS_2
    Also note that a post-ID description (e.g. "Variance along x") is
    optional and that units may be specified at the end of a line in brackets.
    

## SExtractor.read {doc}

        Read input data (file-like object, filename, list of strings, or
        single string) into a Table and return the result.
        

## SExtractor.read#if:'comments' in out.meta {lead}
remove the comments
