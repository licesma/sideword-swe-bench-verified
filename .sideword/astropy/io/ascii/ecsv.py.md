---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Define the Enhanced Character-Separated-Values (ECSV) which allows for reading and
writing all the meta data associated with an astropy Table object.


## EcsvHeader {doc}
Header class for which the column definition line starts with the
    comment character.  See the :class:`CommentedHeader` class  for an example.
    

## EcsvHeader.process_lines {doc}
Return only non-blank lines that start with the comment regexp.  For these
        lines strip out the matching characters and leading/trailing whitespace.

## EcsvHeader.process_lines#for:line in lines/if:match/else/return {lead}
Stop iterating on first failed match for a non-blank line

## EcsvHeader.write {doc}

        Write header information in the ECSV ASCII format.  This format
        starts with a delimiter separated list of the column names in order
        to make this format readable by humans and simple csv-type readers.
        It then encodes the full table meta and column attributes and meta
        as YAML and pretty-prints this in the header.  Finally the delimited
        column names are repeated again, for humans and readers that look
        for the *last* comment line as defining the column names.
        

## EcsvHeader.write#assign:header {lead}
Now assemble the header dict that will be serialized by the YAML dumper

## EcsvHeader.write#if:self.splitter.delimiter != ' ' {lead}
Set the delimiter only for the non-default option(s)

## EcsvHeader.write_comments {doc}

        Override the default write_comments to do nothing since this is handled
        in the custom write method.
        

## EcsvHeader.update_meta {doc}

        Override the default update_meta to do nothing.  This process is done
        in get_cols() for this reader.
        

## EcsvHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines``.

        Parameters
        ----------
        lines : list
            List of table lines

        

## EcsvHeader.get_cols#assign:raw_lines {lead}
Cache a copy of the original input lines before processing below

## EcsvHeader.get_cols#assign:lines {lead}
Extract non-blank comment (header) lines with comment character stripped

## EcsvHeader.get_cols#assign:ecsv_header_re {lead}
Validate that this is a ECSV file

## EcsvHeader.get_cols#if:not match {post}
ecsv_version could be constructed here, but it is not currently used.

## EcsvHeader.get_cols#assign:header_cols {lead}
Create the list of io.ascii column objects from `header`

## EcsvHeader.get_cols#assign:header_line {lead}
Read the first non-commented line of table and split to get the CSV
header column names.  This is essentially what the Basic reader does.

## EcsvHeader.get_cols#if:header_names != self.names {lead}
Check for consistency of the ECSV vs. CSV header column names

## EcsvHeader.get_cols#call:self._set_cols_from_names {lead}
BaseHeader method to create self.cols, which is a list of
io.ascii.core.Column objects (*not* Table Column objects).

## EcsvHeader.get_cols#for:col in self.cols {lead}
Transfer attributes from the column descriptor stored in the input
header YAML metadata to the new columns to create this table.

## EcsvHeader.get_cols#for:col in self.cols/if:col.dtype == 'string' {lead}
ECSV "string" means numpy dtype.kind == 'U' AKA str in Python 3

## EcsvOutputter {doc}

    After reading the input lines and processing, convert the Reader columns
    and metadata to an astropy.table.Table object.  This overrides the default
    converters to be an empty list because there is no "guessing" of the
    conversion function.
    

## EcsvOutputter.__call__#assign:out~1 {lead}
Convert to a Table with all plain Column subclass columns

## EcsvOutputter.__call__#assign:out~2 {lead}
If mixin columns exist (based on the special '__mixin_columns__'
key in the table ``meta``), then use that information to construct
appropriate mixin columns and remove the original data columns.
If no __mixin_columns__ exists then this function just passes back
the input table.

## Ecsv.update_table_data {doc}

        Update table columns in place if mixin columns are present.

        This is a hook to allow updating the table columns after name
        filtering but before setting up to write the data.  This is currently
        only used by ECSV and is otherwise just a pass-through.

        Parameters
        ----------
        table : `astropy.table.Table`
            Input table for writing

        Returns
        -------
        table : `astropy.table.Table`
            Output table for writing
        
