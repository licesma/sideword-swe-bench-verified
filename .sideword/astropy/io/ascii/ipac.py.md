---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

ipac.py:
  Classes to read IPAC table format

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## IpacHeaderSplitter {doc}
Splitter for Ipac Headers.

    This splitter is similar its parent when reading, but supports a
    fixed width format (as required for Ipac table headers) for writing.
    

## IpacHeader {doc}
IPAC table header.

## IpacHeader.col_type_list {lead}
Defined ordered list of possible types.  Ordering is needed to
distinguish between "d" (double) and "da" (date) as defined by
the IPAC standard for abbreviations.  This gets used in get_col_type().

## IpacHeader.process_lines {doc}
Generator to yield IPAC header lines, i.e. those starting and ending with
        delimiter character (with trailing whitespace stripped).
        

## IpacHeader.update_meta {doc}

        Extract table-level comments and keywords for IPAC table.  See:
        https://irsa.ipac.caltech.edu/applications/DDGEN/Doc/ipac_tbl.html#kw.
        

## IpacHeader.update_meta.process_keyword_value {doc}

            Take a string value and convert to float, int or str, and strip quotes
            as needed.
            

## IpacHeader.update_meta.process_keyword_value#try/except:Exception/try/except:Exception/for:quote in ('"', "'") {lead}
Strip leading/trailing quote.  The spec says that a matched pair
of quotes is required, but this code will allow a non-quoted value.

## IpacHeader.update_meta#for:line in lines/if:not line.startswith("\\") {lead}
Keywords and comments start with "\".  Once the first non-slash
line is seen then bail out.

## IpacHeader.update_meta#for:line in lines/if:m/if:name in keywords and isinstance(val, str) {lead}
IPAC allows for continuation keywords, e.g.
\SQL     = 'WHERE '
\SQL     = 'SELECT (25 column names follow in next row.)'

## IpacHeader.update_meta#for:line in lines/if:m/else/if:line.startswith("\\ ") {lead}
Comment is required to start with "\ "

## IpacHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines``.

        Based on the previously set Header attributes find or create the column names.
        Sets ``self.cols`` with the list of Columns.

        Parameters
        ----------
        lines : list
            List of table lines

        

## IpacHeader.get_cols#assign:header_lines {lead}
generator returning valid header lines

## IpacHeader.get_cols#assign:cols {lead}
Generate column definitions

## IpacHeader.get_cols#for:i, name in enumerate(header_vals[0])/if:len(header_vals) > 2/assign:col.unit {trail}
Can't strip dashes here

## IpacHeader.get_cols#for:i, name in enumerate(header_vals[0])/if:len(header_vals) > 3/assign:null {lead}
The IPAC null value corresponds to the io.ascii bad_value.
In this case there isn't a fill_value defined, so just put
in the minimal entry that is sure to convert properly to the
required type.

Strip spaces but not dashes (not allowed in NULL row per
https://github.com/astropy/astropy/issues/361)

## IpacHeader.get_cols#for:i, name in enumerate(header_vals[0])/if:self.ipac_definition == "right" {lead}
Correct column start/end based on definition

## IpacHeader.str_vals#for:col in self.cols/assign:null {lead}
This may be incompatible with mixin columns

## IpacHeader.str_vals#for:col in self.cols/try/except:Exception/call:nullist.append {lead}
It is possible that null and the column values have different
data types (e.g. number and null = 'null' (i.e. a string).
This could cause all kinds of exceptions, so a catch all
block is needed here

## IpacHeader.write {doc}
Write header.

        The width of each column is determined in Ipac.write. Writing the header
        must be delayed until that time.
        This function is called from there, once the width information is
        available.
        

## IpacData {doc}
IPAC table data reader.

## IpacData.write {doc}
IPAC writer, modified from FixedWidth writer.

## Ipac.__init__#if:definition in ["ignore", "left", "right"] {lead}
Usually the header is not defined in __init__, but here it need a keyword

## Ipac.write {doc}

        Write ``table`` as list of strings.

        Parameters
        ----------
        table : `~astropy.table.Table`
            Input table data

        Returns
        -------
        lines : list
            List of strings corresponding to ASCII table

        

## Ipac.write#call:self.data.fill_values.append {lead}
Set a default null value for all columns by adding at the end, which
is the position with the lowest priority.
We have to do it this late, because the fill_value
defined in the class can be overwritten by ui.write

## Ipac.write#assign:self.header.cols~1 {lead}
Check column names before altering

## Ipac.write#call:self._check_multidim_table {lead}
Check that table has only 1-d columns.

## Ipac.write#assign:new_cols {lead}
Now use altered columns

## Ipac.write#assign:self.header.cols~2 {lead}
link information about the columns to the writer object (i.e. self)

## Ipac.write#assign:lines {lead}
Write header and data to lines list

## Ipac.write#if:"comments" in table.meta {lead}
Write meta information

## Ipac.write#if:"keywords" in table.meta/for:keyword in keydict/try/call:lines.append/arg:f"\\{keyword.strip()}={val!r}" {post}
meta is not standardized: Catch some common Errors.

## Ipac.write#call:self.data._set_fill_values {lead}
Usually, this is done in data.write, but since the header is written
first, we need that here.

## Ipac.write#for:i, col in enumerate(table.columns.values())~1 {lead}
get header and data as strings to find width of each column

## Ipac.write#assign:data_str_vals {lead}
keep data_str_vals because they take some time to make

## Ipac.write#for:i, col in enumerate(table.columns.values())~2/if:data_str_vals {lead}
FIXME: In Python 3.4, use max([], default=0).
See: https://docs.python.org/3/library/functions.html#max

## Ipac.write#call:self.header.write {lead}
then write table
