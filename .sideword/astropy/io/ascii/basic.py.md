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

    Basic table Header Reader

    Set a few defaults for common ascii table formats
    (start at line 0, comments begin with ``#`` and possibly white space)
    

## BasicData {doc}

    Basic table Data Reader

    Set a few defaults for common ascii table formats
    (start at line 1, comments begin with ``#`` and possibly white space)
    

## Basic {doc}

    Read a character-delimited table with a single header line at the top
    followed by data lines to the end of the table.  Lines beginning with # as
    the first non-whitespace character are comments.  This reader is highly
    configurable.
    ::

        rdr = ascii.get_reader(Reader=ascii.Basic)
        rdr.header.splitter.delimiter = ' '
        rdr.data.splitter.delimiter = ' '
        rdr.header.start_line = 0
        rdr.data.start_line = 1
        rdr.data.end_line = None
        rdr.header.comment = r'\s*#'
        rdr.data.comment = r'\s*#'

    Example table::

      # Column definition is the first uncommented line
      # Default delimiter is the space character.
      apples oranges pears

      # Data starts after the header column definition, blank lines ignored
      1 2 3
      4 5 6
    

## NoHeaderHeader {doc}

    Reader for table header without a header

    Set the start of header line number to `None`, which tells the basic
    reader there is no header line.
    

## NoHeaderData {doc}

    Reader for table data without a header

    Data starts at first uncommented line since there is no header line.
    

## NoHeader {doc}

    Read a table with no header line.  Columns are autonamed using
    header.auto_format which defaults to "col%d".  Otherwise this reader
    the same as the :class:`Basic` class from which it is derived.  Example::

      # Table data
      1 2 "hello there"
      3 4 world
    

## CommentedHeaderHeader {doc}

    Header class for which the column definition line starts with the
    comment character.  See the :class:`CommentedHeader` class  for an example.
    

## CommentedHeaderHeader.process_lines {doc}

        Return only lines that start with the comment regexp.  For these
        lines strip out the matching characters.
        

## CommentedHeader {doc}

    Read a file where the column names are given in a line that begins with
    the header comment character. ``header_start`` can be used to specify the
    line index of column names, and it can be a negative index (for example -1
    for the last commented line).  The default delimiter is the <space>
    character.::

      # col1 col2 col3
      # Comment line
      1 2 3
      4 5 6
    

## CommentedHeader.read {doc}

        Read input data (file-like object, filename, list of strings, or
        single string) into a Table and return the result.
        

## CommentedHeader.read#if:'comments' in out.meta {lead}
Strip off first comment since this is the header line for
commented_header format.

## CommentedHeader.write_header {doc}

        Write comment lines after, rather than before, the header.
        

## TabHeaderSplitter {doc}
Split lines on tab and do not remove whitespace

## TabDataSplitter {doc}

    Don't strip data value whitespace since that is significant in TSV tables
    

## TabHeader {doc}

    Reader for header of tables with tab separated header
    

## TabData {doc}

    Reader for data of tables with tab separated data
    

## Tab {doc}

    Read a tab-separated file.  Unlike the :class:`Basic` reader, whitespace is
    not stripped from the beginning and end of either lines or individual column
    values.

    Example::

      col1 <tab> col2 <tab> col3
      # Comment line
      1 <tab> 2 <tab> 5
    

## CsvSplitter {doc}

    Split on comma for CSV (comma-separated-value) tables
    

## CsvHeader {doc}

    Header that uses the :class:`astropy.io.ascii.basic.CsvSplitter`
    

## CsvData {doc}

    Data that uses the :class:`astropy.io.ascii.basic.CsvSplitter`
    

## Csv {doc}

    Read a CSV (comma-separated-values) file.

    Example::

      num,ra,dec,radius,mag
      1,32.23222,10.1211,0.8,18.1
      2,38.12321,-88.1321,2.2,17.0

    Plain csv (comma separated value) files typically contain as many entries
    as there are columns on each line. In contrast, common spreadsheet editors
    stop writing if all remaining cells on a line are empty, which can lead to
    lines where the rightmost entries are missing. This Reader can deal with
    such files.
    Masked values (indicated by an empty '' field value when reading) are
    written out in the same way with an empty ('') field.  This is different
    from the typical default for `astropy.io.ascii` in which missing values are
    indicated by ``--``.

    Example::

      num,ra,dec,radius,mag
      1,32.23222,10.1211
      2,38.12321,-88.1321,2.2,17.0
    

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

    Header for RDB tables
    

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
    

## Rdb {doc}

    Read a tab-separated file with an extra line after the column definition
    line.  The RDB format meets this definition.  Example::

      col1 <tab> col2 <tab> col3
      N <tab> S <tab> N
      1 <tab> 2 <tab> 5

    In this reader the second line is just ignored.
    
