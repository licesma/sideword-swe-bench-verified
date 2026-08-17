---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
 An extensible ASCII table reader and writer.

core.py:
  Core base classes and functions for reading and writing tables.

:Copyright: Smithsonian Astrophysical Observatory (2010)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## FORMAT_CLASSES {lead}
Global dictionary mapping format arg to the corresponding Reader class

## FAST_CLASSES {lead}
Similar dictionary for fast readers

## CsvWriter.replace_sentinel {lead}
Random 16-character string that gets injected instead of any
empty fields and is then replaced post-write with doubled-quotechar.
Created with:
''.join(random.choice(string.printable[:90]) for _ in range(16))

## CsvWriter.temp_out {lead}
Temporary StringIO for catching the real csv.writer() object output

## CsvWriter.writerow {doc}

        Similar to csv.writer.writerow but with the custom quoting behavior.
        Returns the written string instead of the length of that string.
        

## CsvWriter.writerow#if:self.quote_empty {lead}
If QUOTE_MINIMAL and space-delimited then replace empty fields with
the sentinel value.

## CsvWriter.writerows {doc}

        Similar to csv.writer.writerows but with the custom quoting behavior.
        Returns the written string instead of the length of that string.
        

## CsvWriter.writerows#if:self.quote_empty {lead}
If QUOTE_MINIMAL and space-delimited then replace empty fields with
the sentinel value.

## CsvWriter._writerow {doc}

        Call ``writerow_func`` (either writerow or writerows) with ``values``.
        If it has empty fields that have been replaced then change those
        sentinel strings back to quoted empty strings, e.g. ``""``.
        

## CsvWriter._writerow#call:self.temp_out.seek {lead}
Clear the temporary StringIO buffer that self.writer writes into and
then call the real csv.writer().writerow or writerows with values.

## CsvWriter._writerow#if:self.csvfile {lead}
self.csvfile is defined then write the output.  In practice the pure
Python writer calls with csvfile=None, while the fast writer calls with
a file-like object.

## MaskedConstant {doc}
A trivial extension of numpy.ma.masked

    We want to be able to put the generic term ``masked`` into a dictionary.
    The constant ``numpy.ma.masked`` is not hashable (see
    https://github.com/numpy/numpy/issues/4660), so we need to extend it
    here with a hash value.
    

## MaskedConstant.__hash__ {doc}
All instances of this class shall have the same hash.

## MaskedConstant.__hash__#return {lead}
Any large number will do.

## InconsistentTableError {doc}

    Indicates that an input table is inconsistent in some way.

    The default behavior of ``BaseReader`` is to throw an instance of
    this class if a data row doesn't match the header.
    

## OptionalTableImportError {doc}

    Indicates that a dependency for table reading is not present.

    An instance of this class is raised whenever an optional reader
    with certain required dependencies cannot operate because of
    an ImportError.
    

## ParameterError {doc}

    Indicates that a reader cannot handle a passed parameter.

    The C-based fast readers in ``io.ascii`` raise an instance of
    this error class upon encountering a parameter that the
    C engine cannot handle.
    

## FastOptionsError {doc}

    Indicates that one of the specified options for fast
    reading is invalid.
    

## NoType {doc}

    Superclass for ``StrType`` and ``NumType`` classes.

    This class is the default type of ``Column`` and provides a base
    class for other data types.
    

## StrType {doc}

    Indicates that a column consists of text data.
    

## NumType {doc}

    Indicates that a column consists of numerical data.
    

## FloatType {doc}

    Describes floating-point data.
    

## BoolType {doc}

    Describes boolean data.
    

## IntType {doc}

    Describes integer data.
    

## AllType {doc}

    Subclass of all other data types.

    This type is returned by ``convert_numpy`` if the given numpy
    type does not match ``StrType``, ``FloatType``, or ``IntType``.
    

## Column {doc}
Table column.

    The key attributes of a Column object are:

    * **name** : column name
    * **type** : column type (NoType, StrType, NumType, FloatType, IntType)
    * **dtype** : numpy dtype (optional, overrides **type** if set)
    * **str_vals** : list of column values as strings
    * **data** : list of converted column values
    

## Column.type {trail}
Generic type (Int, Float, Str etc)

## Column.dtype {trail}
Numpy dtype if available

## BaseInputter {doc}

    Get the lines from the table input and return a list of lines.

    

## BaseInputter.get_lines {doc}

        Get the lines from the ``table`` input. The input table can be one of:

        * File name
        * String (newline separated) with all header and data lines (must have at least 2 lines)
        * File-like object with read() method
        * List of strings

        Parameters
        ----------
        table : str, file_like, list
            Can be either a file name, string (newline separated) with all header and data
            lines (must have at least 2 lines), a file-like object with a ``read()`` method,
            or a list of strings.

        Returns
        -------
        lines : list
            List of lines
        

## BaseInputter.get_lines#try/except:TypeError/try/expr:table[0] {lead}
See if table supports indexing, slicing, and iteration

## BaseInputter.process_lines {doc}
Process lines for subsequent use.  In the default case do nothing.
        This routine is not generally intended for removing comment lines or
        stripping whitespace.  These are done (if needed) in the header and
        data line processing.

        Override this method if something more has to be done to convert raw
        input lines to the table rows.  For example the
        ContinuationLinesInputter derived class accounts for continuation
        characters if a row is split into lines.

## BaseSplitter {doc}

    Base splitter that uses python's split method to do the work.

    This does not handle quoted values.  A key feature is the formulation of
    __call__ as a generator that returns a list of the split line values at
    each iteration.

    There are two methods that are intended to be overridden, first
    ``process_line()`` to do pre-processing on each input line before splitting
    and ``process_val()`` to do post-processing on each split string value.  By
    default these apply the string ``strip()`` function.  These can be set to
    another function via the instance attribute or be disabled entirely, for
    example::

      reader.header.splitter.process_val = lambda x: x.lstrip()
      reader.data.splitter.process_val = None

    

## BaseSplitter.process_line {doc}
Remove whitespace at the beginning or end of line.  This is especially useful for
        whitespace-delimited files to prevent spurious columns at the beginning or end.

## BaseSplitter.process_val {doc}
Remove whitespace at the beginning or end of value.

## DefaultSplitter {doc}
Default class to split strings into columns using python csv.  The class
    attributes are taken from the csv Dialect class.

    Typical usage::

      # lines = ..
      splitter = ascii.DefaultSplitter()
      for col_vals in splitter(lines):
          for col_val in col_vals:
               ...

    

## DefaultSplitter.process_line {doc}
Remove whitespace at the beginning or end of line.  This is especially useful for
        whitespace-delimited files to prevent spurious columns at the beginning or end.
        If splitting on whitespace then replace unquoted tabs with space first

## DefaultSplitter.__call__ {doc}
Return an iterator over the table ``lines``, where each iterator output
        is a list of the split line values.

        Parameters
        ----------
        lines : list
            List of table lines

        Returns
        -------
        lines : iterator

        

## _replace_tab_with_space {doc}
Replace tabs with spaces in given string, preserving quoted substrings

    Parameters
    ----------
    line : str
        String containing tabs to be replaced with spaces.
    escapechar : str
        Character in ``line`` used to escape special characters.
    quotechar : str
        Character in ``line`` indicating the start/end of a substring.

    Returns
    -------
    line : str
        A copy of ``line`` with tabs replaced by spaces, preserving quoted substrings.
    

## _get_line_index {doc}
Return the appropriate line index, depending on ``line_or_func`` which
    can be either a function, a positive or negative int, or None.
    

## BaseHeader {doc}

    Base table header reader
    

## BaseHeader.update_meta {doc}

        Extract any table-level metadata, e.g. keywords, comments, column metadata, from
        the table ``lines`` and update the OrderedDict ``meta`` in place.  This base
        method extracts comment lines and stores them in ``meta`` for output.
        

## BaseHeader.get_cols {doc}
Initialize the header Column objects from the table ``lines``.

        Based on the previously set Header attributes find or create the column names.
        Sets ``self.cols`` with the list of Columns.

        Parameters
        ----------
        lines : list
            List of table lines

        

## BaseHeader.get_cols#if:start_line is None/try {lead}
No header line so auto-generate names from n_data_cols
Get the data values from the first line of table data to determine n_data_cols

## BaseHeader.get_cols#if:start_line is None/else/for:i, line in enumerate(self.process_lines(lines))/else {trail}
No header line matching

## BaseHeader.process_lines {doc}
Generator to yield non-blank and non-comment lines

## BaseHeader.process_lines#for:line in lines {lead}
Yield non-comment lines

## BaseHeader.colnames {doc}
Return the column names of the table

## BaseHeader.check_column_names {doc}

        Check column names.

        This must be done before applying the names transformation
        so that guessing will fail appropriately if ``names`` is supplied.
        For instance if the basic reader is given a table with no column header
        row.

        Parameters
        ----------
        names : list
            User-supplied list of column names
        strict_names : bool
            Whether to impose extra requirements on names
        guessing : bool
            True if this method is being called while guessing the table format
        

## BaseHeader.check_column_names#if:strict_names/assign:bads {lead}
Impose strict requirements on column names (normally used in guessing)

## BaseHeader.check_column_names#if:guessing and len(self.colnames) <= 1 {lead}
When guessing require at least two columns

## BaseData {doc}

    Base table data reader.
    

## BaseData.__init__#assign:self.fill_values {lead}
Need to make sure fill_values list is instance attribute, not class attribute.
On read, this will be overwritten by the default in the ui.read (thus, in
the current implementation there can be no different default for different
Readers). On write, ui.py does not specify a default, so this line here matters.

## BaseData.process_lines {doc}

        Strip out comment lines and blank lines from list of ``lines``

        Parameters
        ----------
        lines : list
            All lines in table

        Returns
        -------
        lines : list
            List of lines

        

## BaseData.get_data_lines {doc}
Set the ``data_lines`` attribute to the lines slice comprising the
        table data values.

## BaseData.get_data_lines#if:start_line is not None or end_line is not None/else {trail}
Don't copy entire data lines unless necessary

## BaseData.get_str_vals {doc}
Return a generator that returns a list of column values (as strings)
        for each data line.

## BaseData.masks {doc}
Set fill value for each column and then apply that fill value

        In the first step it is evaluated with value from ``fill_values`` applies to
        which column using ``fill_include_names`` and ``fill_exclude_names``.
        In the second step all replacements are done for the appropriate columns.
        

## BaseData._set_fill_values {doc}
Set the fill values of the individual cols based on fill_values of BaseData

        fill values has the following form:
        <fill_spec> = (<bad_value>, <fill_value>, <optional col_name>...)
        fill_values = <fill_spec> or list of <fill_spec>'s

        

## BaseData._set_fill_values#if:self.fill_values/for:col in cols {lead}
when we write tables the columns may be astropy.table.Columns
which don't carry a fill_values by default

## BaseData._set_fill_values#if:self.fill_values/with:suppress(TypeError) {lead}
if input is only one <fill_spec>, then make it a list

## BaseData._set_fill_values#if:self.fill_values/assign:colnames {lead}
Step 1: Set the default list of columns which are affected by
fill_values

## BaseData._set_fill_values#if:self.fill_values/for:replacement in reversed(self.fill_values) {lead}
Step 2a: Find out which columns are affected by this tuple
iterate over reversed order, so last condition is set first and
overwritten by earlier conditions

## BaseData._set_masks {doc}
Replace string values in col.str_vals and set masks

## BaseData._replace_vals {doc}
Replace string values in col.str_vals

## BaseData.str_vals {doc}
convert all values in table to a list of lists of strings

## BaseData._set_col_formats {doc}

        

## convert_numpy {doc}
Return a tuple containing a function which converts a list into a numpy
    array and the type produced by the converter function.

    Parameters
    ----------
    numpy_type : numpy data-type
        The numpy type required of an array returned by ``converter``. Must be a
        valid `numpy type <https://docs.scipy.org/doc/numpy/user/basics.types.html>`_,
        e.g. numpy.int, numpy.uint, numpy.int8, numpy.int64, numpy.float,
        numpy.float64, numpy.str.

    Returns
    -------
    (converter, converter_type) : (function, generic data-type)
        ``converter`` is a function which accepts a list and converts it to a
        numpy array of type ``numpy_type``.
        ``converter_type`` tracks the generic data type produced by the converter
        function.

    Raises
    ------
    ValueError
        Raised by ``converter`` if the list elements could not be converted to
        the required type.
    

## convert_numpy#assign:type_name {lead}
Infer converter type from an instance of numpy_type.

## convert_numpy.bool_converter {doc}

        Convert values "False" and "True" to bools.  Raise an exception
        for any other string values.
        

## convert_numpy.bool_converter#if:len(vals) > 10000 {lead}
Try a smaller subset first for a long array

## BaseOutputter {doc}
Output table as a dict of column objects keyed on column name.  The
    table data are stored as plain python lists within the column objects.
    

## BaseOutputter.converters {post}
Derived classes must define default_converters and __call__

## BaseOutputter._validate_and_copy {doc}
Validate the format for the type converters and then copy those
        which are valid converters for this column (i.e. converter type is
        a subclass of col.type)

## BaseOutputter._convert_vals#for:col in cols/assign:default_converters {lead}
If a specific dtype was specified for a column, then use that
to set the defaults, otherwise use the generic defaults.

## BaseOutputter._convert_vals#for:col in cols/assign:converters {lead}
If the user supplied a specific convert then that takes precedence over defaults

## BaseOutputter._convert_vals#for:col in cols/assign:last_err {lead}
Catch the last error in order to provide additional information
in case all attempts at column conversion fail.  The initial
value of of last_error will apply if no converters are defined
and the first col.converters[0] access raises IndexError.

## BaseOutputter._convert_vals#for:col in cols/while:not hasattr(col, 'data')/try/except:OverflowError/call:warnings.warn {lead}
Overflow during conversion (most likely an int that doesn't fit in native C long).
Put string at the top of the converters list for the next while iteration.

## TableOutputter {doc}

    Output the table as an astropy.table.Table object.
    

## TableOutputter.__call__#call:self._convert_vals {lead}
Sets col.data to numpy array and col.type to io.ascii Type class (e.g.
FloatType) for each col.

## TableOutputter.__call__#assign:masked {lead}
If there are any values that were filled and tagged with a mask bit then this
will be a masked table.  Otherwise use a plain table.

## _apply_include_exclude_names {doc}

    Apply names, include_names and exclude_names to a table.

    Parameters
    ----------
    table : `~astropy.table.Table`
        Input table
    names : list
        List of names to override those in table (set to None to use existing names)
    include_names : list
        List of names to include in output
    exclude_names : list
        List of names to exclude from output (applied after ``include_names``)

    

## _apply_include_exclude_names#if:names is not None/assign:xxxs {lead}
Rename table column names to those passed by user
Temporarily rename with names that are not in `names` or `table.colnames`.
This ensures that rename succeeds regardless of existing names.

## BaseReader {doc}
Class providing methods to read and write an ASCII table using the specified
    header, data, inputter, and outputter instances.

    Typical usage is to instantiate a Reader() object and customize the
    ``header``, ``data``, ``inputter``, and ``outputter`` attributes.  Each
    of these is an object of the corresponding class.

    There is one method ``inconsistent_handler`` that can be used to customize the
    behavior of ``read()`` in the event that a data row doesn't match the header.
    The default behavior is to raise an InconsistentTableError.

    

## BaseReader.__init__#assign:self.data.header {lead}
Data and Header instances benefit from a little cross-coupling.  Header may need to
know about number of data columns for auto-column name generation and Data may
need to know about header (e.g. for fixed-width tables where widths are spec'd in header.

## BaseReader.meta {lead}
Metadata, consisting of table-level meta and column-level meta.  The latter
could include information about column type, description, formatting, etc,
depending on the table meta format.

## BaseReader.read {doc}
Read the ``table`` and return the results in a format determined by
        the ``outputter`` attribute.

        The ``table`` parameter is any string or object that can be processed
        by the instance ``inputter``.  For the base Inputter class ``table`` can be
        one of:

        * File name
        * File-like object
        * String (newline separated) with all header and data lines (must have at least 2 lines)
        * List of strings

        Parameters
        ----------
        table : str, file_like, list
            Input table.

        Returns
        -------
        table : `~astropy.table.Table`
            Output table

        

## BaseReader.read#with:suppress(TypeError) {lead}
If ``table`` is a file then store the name in the ``data``
attribute. The ``table`` is a "file" if it is a string
without the new line specific to the OS.

## BaseReader.read#with:suppress(TypeError)/if:os.linesep not in table + '' {lead}
Strings only

## BaseReader.lines {lead}
Get a list of the lines (rows) in the table

## BaseReader.read#call:self.data.get_data_lines {lead}
Set self.data.data_lines to a slice of lines contain the data rows

## BaseReader.read#call:self.header.update_meta {lead}
Extract table meta values (e.g. keywords, comments, etc).  Updates self.meta.

## BaseReader.read#call:self.header.get_cols {lead}
Get the table column definitions

## BaseReader.read#call:self.header.check_column_names {lead}
Make sure columns are valid

## BaseReader.read#for:i, str_vals in enumerate(self.data.get_str_vals())/if:len(str_vals) != n_cols/if:str_vals is None {lead}
if str_vals is None, we skip this row

## BaseReader.read#for:i, str_vals in enumerate(self.data.get_str_vals())/if:len(str_vals) != n_cols/if:len(str_vals) != n_cols {lead}
otherwise, we raise an error only if it is still inconsistent

## BaseReader.inconsistent_handler {doc}

        Adjust or skip data entries if a row is inconsistent with the header.

        The default implementation does no adjustment, and hence will always trigger
        an exception in read() any time the number of data entries does not match
        the header.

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
            List of strings to be parsed into data entries in the output table. If
            the length of this list does not match ``ncols``, an exception will be
            raised in read().  Can also be None, in which case the row will be
            skipped.
        

## BaseReader.inconsistent_handler#return {lead}
an empty list will always trigger an InconsistentTableError in read()

## BaseReader.comment_lines {doc}
Return lines in the table that match header.comment regexp

## BaseReader.update_table_data {doc}

        Update table columns in place if needed.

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
        

## BaseReader.write {doc}

        Write ``table`` as list of strings.

        Parameters
        ----------
        table : `~astropy.table.Table`
            Input table data.

        Returns
        -------
        lines : list
            List of strings corresponding to ASCII table

        

## BaseReader.write#assign:self.header.cols~1 {lead}
Check column names before altering

## BaseReader.write#call:_apply_include_exclude_names {lead}
In-place update of columns in input ``table`` to reflect column
filtering.  Note that ``table`` is guaranteed to be a copy of the
original user-supplied table.

## BaseReader.write#assign:table {lead}
This is a hook to allow updating the table columns after name
filtering but before setting up to write the data.  This is currently
only used by ECSV and is otherwise just a pass-through.

## BaseReader.write#assign:new_cols {lead}
Now use altered columns

## BaseReader.write#assign:self.header.cols~2 {lead}
link information about the columns to the writer object (i.e. self)

## BaseReader.write#assign:lines {lead}
Write header and data to lines list

## ContinuationLinesInputter {doc}
Inputter where lines ending in ``continuation_char`` are joined
    with the subsequent line.  Example::

      col1 col2 col3
      1 \
      2 3
      4 5 \
      6
    

## ContinuationLinesInputter.no_continue {lead}
If no_continue is not None then lines matching this regex are not subject
to line continuation.  The initial use case here is Daophot.  In this
case the continuation character is just replaced with replace_char.

## WhitespaceSplitter.process_line {doc}
Replace tab with space within ``line`` while respecting quoted substrings

## _get_reader {doc}
Initialize a table reader allowing for common customizations.  See ui.get_reader()
    for param docs.  This routine is for internal (package) use only and is useful
    because it depends only on the "core" module.
    

## _get_reader#if:issubclass(Reader, FastBasic) {trail}
Fast readers handle args separately

## _get_reader#if:'fast_reader' in kwargs/del:kwargs['fast_reader'] {trail}
ignore fast_reader parameter for slow readers

## _get_reader#try {lead}
Issue #855 suggested to set data_start to header_start + default_header_length
Thus, we need to retrieve this from the class definition before resetting these numbers.

## _get_reader#try/except:TypeError {trail}
Start line could be None or an instancemethod

## _get_reader#if:'header_start' in kwargs/if:reader.header.start_line is not None/if:('data_start' not in kwargs) and (default_header_length is not None) and reader._format_name not in ['fixed_width_two_line', 'commented_header'] {lead}
For FixedWidthTwoLine the data_start is calculated relative to the position line.
However, position_line is given as absolute number and not relative to header_start.
So, ignore this Reader here.

## _get_reader#if:'header_start' in kwargs/if:reader.header.start_line is not None/elif:kwargs['header_start'] is not None/raise:ValueError {lead}
User trying to set a None header start to some value other than None

## _get_reader#if:'strict_names' in kwargs {lead}
Strict names is normally set only within the guessing process to
indicate that column names cannot be numeric or have certain
characters at the beginning or end.  It gets used in
BaseHeader.check_column_names().

## _get_writer {doc}
Initialize a table writer allowing for common customizations. This
    routine is for internal (package) use only and is useful because it depends
    only on the "core" module. 

## _get_writer#if:'fill_values' in kwargs and kwargs['fill_values'] is None {lead}
A value of None for fill_values imply getting the default string
representation of masked values (depending on the writer class), but the
machinery expects a list.  The easiest here is to just pop the value off,
i.e. fill_values=None is the same as not providing it at all.

## _get_writer#if:issubclass(Writer, FastBasic) {trail}
Fast writers handle args separately

## _get_writer#if:issubclass(Writer, FastBasic)/elif:fast_writer and 'fast_{0}'.format(Writer._format_name) in FAST_CLASSES/assign:kwargs['fast_writer'] {lead}
Switch to fast writer

## _get_writer#if:'strip_whitespace' in kwargs/if:kwargs['strip_whitespace']/assign:writer.data.splitter.process_val {lead}
Restore the default SplitterClass process_val method which strips
whitespace.  This may have been changed in the Writer
initialization (e.g. Rdb and Tab)

## _get_writer#if:'fill_values' in kwargs/with:suppress(TypeError, IndexError) {lead}
Prepend user-specified values to the class default.

## _get_writer#if:'fill_values' in kwargs/with:suppress(TypeError, IndexError)/expr:kwargs['fill_values'][1] + '' {lead}
Test if it looks like (match, replace_string, optional_colname),
in which case make it a list
