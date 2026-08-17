---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

fixedwidth.py:
  Read or write a table with fixed width columns.

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## FixedWidthSplitter {doc}

    Split line based on fixed start and end positions for each ``col`` in
    ``self.cols``.

    This class requires that the Header class will have defined ``col.start``
    and ``col.end`` for each column.  The reference to the ``header.cols`` gets
    put in the splitter object by the base Reader.read() function just in time
    for splitting data lines by a ``data`` object.

    Note that the ``start`` and ``end`` positions are defined in the pythonic
    style so line[start:end] is the desired substring for a column.  This splitter
    class does not have a hook for ``process_lines`` since that is generally not
    useful for fixed-width input.

    

## FixedWidthHeaderSplitter {doc}
Splitter class that splits on ``|``.

## FixedWidthHeader {doc}

    Fixed width table header reader.
    

## FixedWidthHeader.position_line {trail}
secondary header line position

## FixedWidthHeader.get_line#for:i, line in enumerate(self.process_lines(lines))/else {trail}
No header line matching

## FixedWidthHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines``.

        Based on the previously set Header attributes find or create the column names.
        Sets ``self.cols`` with the list of Columns.

        Parameters
        ----------
        lines : list
            List of table lines

        

## FixedWidthHeader.get_cols#assign:start_line {lead}
See "else" clause below for explanation of start_line and position_line

## FixedWidthHeader.get_cols#if:start_line is None {lead}
If start_line is none then there is no header line.  Column positions are
determined from first data line and column names are either supplied by user
or auto-generated.

## FixedWidthHeader.get_cols#if:start_line is None/assign:data_lines {lead}
data.data_lines attribute already set via self.data.get_data_lines(lines)
in BaseReader.read().  This includes slicing for data_start / data_end.

## FixedWidthHeader.get_cols#if:start_line is None/else/if:position_line is not None {lead}
This bit of code handles two cases:
start_line = <index> and position_line = None
   Single header line where that line is used to determine both the
   column positions and names.
start_line = <index> and position_line = <index2>
   Two header lines where the first line defines the column names and
   the second line defines the column positions

## FixedWidthHeader.get_cols#if:start_line is None/else/if:position_line is not None/assign:line {lead}
Define self.col_starts and self.col_ends so that the call to
get_fixedwidth_params below will use those to find the header
column names.  Note that get_fixedwidth_params returns Python
slice col_ends but expects inclusive col_ends on input (for
more intuitive user interface).

## FixedWidthHeader.get_cols#if:start_line is None/else/if:position_line is not None/if:len(set(line) - {self.splitter.delimiter, " "}) != 1/raise:InconsistentTableError {post}
The line above lies. It accepts white space as well.
We don't want to encourage using three different
characters, because that can cause ambiguities, but white
spaces are so common everywhere that practicality beats
purity here.

## FixedWidthHeader.get_cols#if:start_line is None/else/assign:line {lead}
Get the column names from the header line

## FixedWidthHeader.get_cols#for:i, col in enumerate(self.cols) {lead}
Set column start and end positions.

## FixedWidthHeader.get_fixedwidth_params {doc}

        Split ``line`` on the delimiter and determine column values and
        column start and end positions.  This might include null columns with
        zero length (e.g. for ``header row = "| col1 || col2 | col3 |"`` or
        ``header2_row = "----- ------- -----"``).  The null columns are
        stripped out.  Returns the values between delimiters and the
        corresponding start and end positions.

        Parameters
        ----------
        line : str
            Input line

        Returns
        -------
        vals : list
            List of values.
        starts : list
            List of starting indices.
        ends : list
            List of ending indices.

        

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None {lead}
If column positions are already specified then just use those.
If neither column starts or ends are given, figure out positions
between delimiters. Otherwise, either the starts or the ends have
been given, so figure out whichever wasn't given.

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/assign:starts/arg:self.col_starts {trail}
could be any iterable, e.g. np.array

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/assign:ends {lead}
user supplies inclusive endpoint

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/elif:self.col_starts is None and self.col_ends is None/assign:vals~1 {lead}
There might be a cleaner way to do this but it works...

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/else/if:self.col_starts is not None {lead}
exactly one of col_starts or col_ends is given...

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/else/if:self.col_starts is not None/assign:ends {trail}
Assume each col ends where the next starts

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/else/if:self.col_starts is not None/else {trail}
self.col_ends is not None

## FixedWidthHeader.get_fixedwidth_params#if:self.col_starts is not None and self.col_ends is not None/else/if:self.col_starts is not None/else/assign:starts {trail}
Assume each col starts where the last ended

## FixedWidthHeader.write#pass {lead}
Header line not written until data are formatted.  Until then it is
not known how wide each column will be for fixed width.

## FixedWidthData {doc}

    Base table data reader.
    

## FixedWidthData.write#assign:vals_list {lead}
First part is getting the widths of each column.
List (rows) of list (column values) for data lines

## FixedWidthData.write#assign:hdrs_list {lead}
List (rows) of list (columns values) for header lines.

## FixedWidthData.write#assign:widths {lead}
Widths for data columns

## FixedWidthData.write#if:hdrs_list {lead}
Incorporate widths for header columns (if there are any)

## FixedWidthData.write#for:vals in hdrs_list {lead}
Now collect formatted header and data lines into the output lines

## FixedWidthNoHeaderHeader {doc}
Header reader for fixed with tables with no header line.

## FixedWidthNoHeaderData {doc}
Data reader for fixed width tables with no header line.

## FixedWidthTwoLineHeader {doc}
Header reader for fixed width tables splitting on whitespace.

    For fixed width tables with several header lines, there is typically
    a white-space delimited format line, so splitting on white space is
    needed.
    

## FixedWidthTwoLineDataSplitter {doc}
Splitter for fixed width tables splitting on ``' '``.

## FixedWidthTwoLineData {doc}
Data reader for fixed with tables with two header lines.
