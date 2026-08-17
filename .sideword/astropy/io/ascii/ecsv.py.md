---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Define the Enhanced Character-Separated-Values (ECSV) which allows for reading and
writing all the meta data associated with an astropy Table object.


## ECSV_DATATYPES#item:'float128' {trail}
Raise warning if not one of these standard dtypes

## InvalidEcsvDatatypeWarning {doc}

    ECSV specific Astropy warning class.
    

## EcsvHeader {doc}
Header class for which the column definition line starts with the
    comment character.  See the :class:`CommentedHeader` class  for an example.
    

## EcsvHeader.process_lines {doc}
Return only non-blank lines that start with the comment regexp.  For these
        lines strip out the matching characters and leading/trailing whitespace.

## EcsvHeader.process_lines#for:line in lines/if:match/else/return {lead}
Stop iterating on first failed match for a non-blank line

## EcsvHeader.write {doc}

        Write header information in the ECSV ASCII format.

        This function is called at the point when preprocessing has been done to
        convert the input table columns to `self.cols` which is a list of
        `astropy.io.ascii.core.Column` objects. In particular `col.str_vals`
        is available for each column with the string representation of each
        column item for output.

        This format starts with a delimiter separated list of the column names
        in order to make this format readable by humans and simple csv-type
        readers. It then encodes the full table meta and column attributes and
        meta as YAML and pretty-prints this in the header.  Finally the
        delimited column names are repeated again, for humans and readers that
        look for the *last* comment line as defining the column names.
        

## EcsvHeader.write#assign:header {lead}
Now assemble the header dict that will be serialized by the YAML dumper

## EcsvHeader.write#if:self.splitter.delimiter != ' ' {lead}
Set the delimiter only for the non-default option(s)

## EcsvHeader.write_comments {doc}

        WRITE: Override the default write_comments to do nothing since this is handled
        in the custom write method.
        

## EcsvHeader.update_meta {doc}

        READ: Override the default update_meta to do nothing.  This process is done
        in get_cols() for this reader.
        

## EcsvHeader.get_cols {doc}

        READ: Initialize the header Column objects from the table ``lines``.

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

## EcsvHeader.get_cols#for:col in self.cols/if:col.dtype not in ECSV_DATATYPES {lead}
Warn if col dtype is not a valid ECSV datatype, but allow reading for
back-compatibility with existing older files that have numpy datatypes
like datetime64 or object or python str, which are not in the ECSV standard.

## EcsvHeader.get_cols#for:col in self.cols/assign:subtype {lead}
Subtype is written like "int64[2,null]" and we want to split this
out to "int64" and [2, None].

## EcsvHeader.get_cols#for:col in self.cols/for:attr in ('dtype', 'subtype') {lead}
Convert ECSV "string" to numpy "str"

## EcsvHeader.get_cols#for:col in self.cols/if:col.subtype == 'json' {lead}
ECSV subtype of 'json' maps to numpy 'object' dtype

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

## EcsvOutputter._convert_vals {doc}
READ: Convert str_vals in `cols` to final arrays with correct dtypes.

        This is adapted from ``BaseOutputter._convert_vals``. In the case of ECSV
        there is no guessing and all types are known in advance. A big change
        is handling the possibility of JSON-encoded values, both unstructured
        object data and structured values that may contain masked data.
        

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object' {lead}
1-d or N-d object columns are serialized as JSON.

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None {lead}
Variable length arrays with shape (n, m, ..., *) for fixed
n, m, .. and variable in last axis. Masked values here are
not currently supported.

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/if:hasattr(col, 'mask') {lead}
Empty (blank) values in original ECSV are changed to "0"
in str_vals with corresponding col.mask being created and
set accordingly. Instead use an empty list here.

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/assign:col_vals {lead}
Remake as a 1-d object column of numpy ndarrays or
MaskedArray using the datatype specified in the ECSV file.

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/for:str_val in col.str_vals/assign:obj_val/arg:str_val {trail}
list or nested lists

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/for:str_val in col.str_vals/try/except:TypeError/assign:data {lead}
obj_val has entries that are inconsistent with
dtype. For a valid ECSV file the only possibility
is None values (indicating missing values).

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/for:str_val in col.str_vals/try/except:TypeError/assign:mask {lead}
Replace all the None with an appropriate fill value

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape and col.shape[-1] is None/assign:col.data {lead}
np.array(col_vals_arr, dtype=object) fails ?? so this workaround:

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape {lead}
Multidim columns with consistent shape (n, m, ...). These
might be masked.

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape/if:hasattr(col, 'mask') {lead}
Change empty (blank) values in original ECSV to something
like "[[null, null],[null,null]]" so subsequent JSON
decoding works. Delete `col.mask` so that later code in
core TableOutputter.__call__() that deals with col.mask
does not run (since handling is done here already).

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape/assign:data {lead}
Make a numpy object array of col_vals to look for None
(masked values)

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape/if:not np.any(mask)/assign:col.data {lead}
No None's, just convert to required dtype

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape/if:not np.any(mask)/else/assign:kind {lead}
Replace all the None with an appropriate fill value

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/elif:col.shape/if:not np.any(mask)/else/assign:col.data {lead}
Finally make a MaskedArray with the filled data + mask

## EcsvOutputter._convert_vals#for:col in cols/try/if:col.subtype == 'object'/else {lead}
Regular scalar value column

## EcsvData._set_fill_values {doc}
READ: Set the fill values of the individual cols based on fill_values of BaseData

        For ECSV handle the corner case of data that has been serialized using
        the serialize_method='data_mask' option, which writes the full data and
        mask directly, AND where that table includes a string column with zero-length
        string entries ("") which are valid data.

        Normally the super() method will set col.fill_value=('', '0') to replace
        blanks with a '0'.  But for that corner case subset, instead do not do
        any filling.
        

## EcsvData._set_fill_values#try {lead}
Get the serialized columns spec.  It might not exist and there might
not even be any table meta, so punt in those cases.

## EcsvData._set_fill_values#for:col in cols {lead}
Got some serialized columns, so check for string type and serialized
as a MaskedColumn.  Without 'data_mask', MaskedColumn objects are
stored to ECSV as normal columns.

## EcsvData._set_fill_values#for:col in cols/if:col.dtype == 'str' and col.name in scs and scs[col.name]['__class__'] == 'astropy.table.column.MaskedColumn'/assign:col.fill_values {trail}
No data value replacement

## EcsvData.str_vals {doc}
WRITE: convert all values in table to a list of lists of strings

        This version considerably simplifies the base method:
        - No need to set fill values and column formats
        - No per-item formatting, just use repr()
        - Use JSON for object-type or multidim values
        - Only Column or MaskedColumn can end up as cols here.
        - Only replace masked values with "", not the generalized filling
        

## EcsvData.str_vals#for:col in self.cols/if:hasattr(col, 'mask') and col.ndim == 1 {lead}
Replace every masked value in a 1-d column with an empty string.
For multi-dim columns this gets done by JSON via "null".

## Ecsv.max_ndim {trail}
No limit on column dimensionality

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
        
