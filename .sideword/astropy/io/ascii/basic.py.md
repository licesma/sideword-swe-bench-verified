---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

basic.py:
  Basic table read / write functionality for simple character
  delimited files with various options for column header definition.

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## BasicHeader {doc}

    Basic table Header Reader.

    Set a few defaults for common ascii table formats
    (start at line 0, comments begin with ``#`` and possibly white space)
    

## BasicData {doc}

    Basic table Data Reader.

    Set a few defaults for common ascii table formats
    (start at line 1, comments begin with ``#`` and possibly white space)
    

## NoHeaderHeader {doc}

    Reader for table header without a header.

    Set the start of header line number to `None`, which tells the basic
    reader there is no header line.
    

## NoHeaderData {doc}

    Reader for table data without a header.

    Data starts at first uncommented line since there is no header line.
    

## CommentedHeaderHeader {doc}

    Header class for which the column definition line starts with the
    comment character.  See the :class:`CommentedHeader` class  for an example.
    

## CommentedHeaderHeader.process_lines {doc}

        Return only lines that start with the comment regexp.  For these
        lines strip out the matching characters.
        

## CommentedHeader.read {doc}

        Read input data (file-like object, filename, list of strings, or
        single string) into a Table and return the result.
        

## CommentedHeader.read#if:"comments" in out.meta {lead}
Strip off the comment line set as the header line for
commented_header format (first by default).

## CommentedHeader.write_header {doc}

        Write comment lines after, rather than before, the header.
        

## TabHeaderSplitter {doc}
Split lines on tab and do not remove whitespace.

## TabDataSplitter {doc}

    Don't strip data value whitespace since that is significant in TSV tables.
    

## TabHeader {doc}

    Reader for header of tables with tab separated header.
    

## TabData {doc}

    Reader for data of tables with tab separated data.
    

## CsvSplitter {doc}

    Split on comma for CSV (comma-separated-value) tables.
    

## CsvHeader {doc}

    Header that uses the :class:`astropy.io.ascii.basic.CsvSplitter`.
    

## CsvData {doc}

    Data that uses the :class:`astropy.io.ascii.basic.CsvSplitter`.
    

## Csv.inconsistent_handler {doc}

        Adjust row if it is too short.

        If a data row is shorter than the header, add empty values to make it the
        right length.
        Note that this will *not* be called if the row already matches the header.

        Parameters
        ----------
        str_vals : list
            A list of value strings from the current row of the table.
        ncols : int
            The expected number of entries from the table header.

        Returns
        -------
        str_vals : list
            List of strings to be parsed into data entries in the output table.
        

## RdbHeader {doc}

    Header for RDB tables.
    

## RdbHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines``.

        This is a specialized get_cols for the RDB type:
        Line 0: RDB col names
        Line 1: RDB col definitions
        Line 2+: RDB data rows

        Parameters
        ----------
        lines : list
            List of table lines

        Returns
        -------
        None

        

## RdbHeader.get_cols#assign:header_lines/arg:lines {trail}
this is a generator

## RdbHeader.write#for:col in self.cols/assign:rdb_type {lead}
Check if dtype.kind is string or unicode.  See help(np.core.numerictypes)

## RdbData {doc}

    Data reader for RDB data. Starts reading at line 2.
    
