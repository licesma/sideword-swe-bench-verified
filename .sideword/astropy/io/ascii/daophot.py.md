---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

An extensible ASCII table reader and writer.

Classes to read DAOphot table format

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## DaophotHeader {doc}

    Read the header from a file produced by the IRAF DAOphot routine.
    

## DaophotHeader.re_format {lead}
Regex for extracting the format strings

## DaophotHeader.parse_col_defs {doc}
Parse a series of column definition lines.

        Examples
        --------
        When parsing, there may be several such blocks in a single file
        (where continuation characters have already been stripped).
        #N ID    XCENTER   YCENTER   MAG         MERR          MSKY           NITER
        #U ##    pixels    pixels    magnitudes  magnitudes    counts         ##
        #F %-9d  %-10.3f   %-10.3f   %-12.3f     %-14.3f       %-15.7g        %-6d
        

## DaophotHeader.parse_col_defs#assign:stripper {lead}
Function to strip identifier lines

## DaophotHeader.parse_col_defs#if:self.data.is_multiline {lead}
Save the original columns so we can use it later to reconstruct the
original header for writing

## DaophotHeader.parse_col_defs#if:self.data.is_multiline/assign:last_names, last_units, last_formats {lead}
Database contains multi-aperture data.
Autogen column names, units, formats from last row of column headers

## DaophotHeader.parse_col_defs#if:self.data.is_multiline/for:i in np.arange(1, N_multiline + 1).astype("U2")/assign:extended_names {lead}
extra column names eg. RAPERT2, SUM2 etc...

## DaophotHeader.parse_col_defs#if:self.data.is_multiline/for:i in np.arange(1, N_multiline + 1).astype("U2")/if:i == "1" {trail}
Enumerate the names starting at 1

## DaophotHeader.parse_col_defs#assign:get_col_width {lead}
Get column widths from column format specifiers

## DaophotHeader.parse_col_defs#assign:row_widths {lead}
original data format might be shorter than 80 characters and filled with spaces

## DaophotHeader.parse_col_defs#for:w, r in zip(col_widths, row_short) {lead}
fix last column widths

## DaophotHeader.parse_col_defs#assign:coldef_dict~2 {lead}
merge the multi-line header data into single line data

## DaophotHeader.update_meta {doc}

        Extract table-level keywords for DAOphot table.  These are indicated by
        a leading '#K ' prefix.
        

## DaophotHeader.update_meta#assign:Nlines {lead}
self.lines = self.get_header_lines(lines)

## DaophotHeader.update_meta#if:Nlines > 0/assign:get_line_id {lead}
Group the header lines according to their line identifiers (#K,
\#N, #U, #F or just # (spacer line)) function that grabs the line
identifier

## DaophotHeader.update_meta#if:Nlines > 0/assign:gid, groups {lead}
Group lines by the line identifier ('#N', '#U', '#F', '#K') and
capture line index

## DaophotHeader.update_meta#if:Nlines > 0/assign:grouped_lines, gix {lead}
Groups of lines and their indices

## DaophotHeader.update_meta#if:Nlines > 0/assign:grouped_lines_dict {lead}
Dict of line groups keyed by line identifiers

## DaophotHeader.update_meta#if:Nlines > 0/if:"#K" in grouped_lines_dict {lead}
Update the table_meta keywords if necessary

## DaophotHeader.extract_keyword_line {doc}

        Extract info from a header keyword line (#K).
        

## DaophotHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines`` for a DAOphot
        header.  The DAOphot header is specialized so that we just copy the entire BaseHeader
        get_cols routine and modify as needed.

        Parameters
        ----------
        lines : list
            List of table lines

        Returns
        -------
        col : list
            List of table Columns
        

## DaophotHeader.get_cols#call:self._set_cols_from_names {lead}
Create the list of io.ascii column objects

## DaophotHeader.get_cols#assign:coldefs {lead}
Set unit and format as needed.

## DaophotHeader.get_cols#assign:col_width {lead}
Set column start and end positions.

## DaophotHeader.get_cols#call:self.data.fill_values.append {lead}
INDEF is the missing value marker

## DaophotData.get_data_lines#if:self.is_multiline {lead}
Special case for multiline daophot databases. Extract the aperture
values from the first multiline data block

## DaophotData.get_data_lines#if:self.is_multiline/assign:aplist {lead}
Grab the first column of the special block (aperture values) and
recreate the aperture description string

## DaophotData.get_data_lines#call:core.BaseData.get_data_lines {lead}
Set self.data.data_lines to a slice of lines contain the data rows

## DaophotInputter.search_multiline {doc}

        Search lines for special continuation character to determine number of
        continued rows in a datablock.  For efficiency, depth gives the upper
        limit of lines to search.
        

## DaophotInputter.search_multiline#param:self {post}
The list of apertures given in the #K APERTURES keyword may not be
complete!!  This happens if the string description of the aperture
list is longer than the field width of the #K APERTURES field.  In
this case we have to figure out how many apertures there are based on
the file structure.

## DaophotInputter.search_multiline#assign:data_start {lead}
Find first non-comment line

## DaophotInputter.search_multiline#if:data_start is None {lead}
No data in lines[:depth].  This may be because there is no data in
the file, or because the header is really huge.  If the latter,
increasing the search depth should help

## DaophotInputter.search_multiline#assign:first_special {lead}
Find first line ending on special row continuation character '*'
indexed relative to data_start

## DaophotInputter.search_multiline#if:first_special is None {trail}
no special lines

## DaophotInputter.search_multiline#assign:last_special {lead}
last line ending on special '*', but not on line continue '/'

## DaophotInputter.search_multiline#assign:last_special/arg:special[data_start + first_special : depth] {post}
index relative to first_special

## DaophotInputter.search_multiline#assign:markers {lead~1}
if first_special is None: #no end of special lines within search
depth!  increase search depth return self.search_multiline( lines,
depth=2*depth )

## DaophotInputter.search_multiline#assign:markers {lead~2}
indexing now relative to line[0]

## DaophotInputter.search_multiline#assign:multiline_block {lead}
multiline portion of first data block

## DaophotInputter.process_lines#assign:self.data.header.lines {lead}
set the header lines returned by the search as a attribute of the header

## Daophot.__init__#assign:self.inputter.data {lead}
The inputter needs to know about the data (see DaophotInputter.process_lines)
