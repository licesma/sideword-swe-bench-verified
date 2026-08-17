---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _use_str_for_masked_values {lead}
The first three functions are helpers for _auto_format_func

## _use_str_for_masked_values {doc}
Wrap format function to trap masked values.

    String format functions and most user functions will not be able to deal
    with masked values, so we wrap them to ensure they are passed to str().
    

## _possible_string_format_functions {doc}
Iterate through possible string-derived format functions.

    A string can either be a format specifier for the format built-in,
    a new-style format string, or an old-style format string.
    

## get_auto_format_func {doc}

    Return a wrapped ``auto_format_func`` function which is used in
    formatting table columns.  This is primarily an internal function but
    gets used directly in other parts of astropy, e.g. `astropy.io.ascii`.

    Parameters
    ----------
    col_name : object, optional
        Hashable object to identify column like id or name. Default is None.

    possible_string_format_functions : func, optional
        Function that yields possible string formatting functions
        (defaults to internal function to do this).

    Returns
    -------
    Wrapped ``auto_format_func`` function
    

## get_auto_format_func._auto_format_func {doc}
Format ``val`` according to ``format_`` for a plain format specifier,
        old- or new-style format strings, or using a user supplied function.
        More importantly, determine and cache (in _format_funcs) a function
        that will do this subsequently.  In this way this complicated logic is
        only done for the first value.

        Returns the formatted value.
        

## get_auto_format_func._auto_format_func#if:callable(format_)/try~1/except:Exception/if:val is np.ma.masked {lead}
For a masked element, the format function call likely failed
to handle it.  Just return the string representation for now,
and retry when a non-masked value comes along.

## get_auto_format_func._auto_format_func#if:callable(format_)/try~2 {lead}
If the user-supplied function handles formatting masked elements, use
it directly.  Otherwise, wrap it in a function that traps them.

## get_auto_format_func._auto_format_func#if:callable(format_)/else/if:val is np.ma.masked {lead}
For a masked element, we cannot set string-based format functions yet,
as all tests below will fail.  Just return the string representation
of masked for now, and retry when a non-masked value comes along.

## get_auto_format_func._auto_format_func#if:callable(format_)/else/for:format_func in possible_string_format_functions(format_)/try/assign:out {lead}
Does this string format method work?

## get_auto_format_func._auto_format_func#if:callable(format_)/else/for:format_func in possible_string_format_functions(format_)/try/if:out == format_ {lead}
Require that the format statement actually did something.

## get_auto_format_func._auto_format_func#if:callable(format_)/else/for:format_func in possible_string_format_functions(format_)/else/raise:ValueError {lead}
None of the possible string functions passed muster.

## get_auto_format_func._auto_format_func#if:callable(format_)/else/assign:format_func {lead}
String-based format functions will fail on masked elements;
wrap them in a function that traps them.

## _get_pprint_include_names {doc}
Get the set of names to show in pprint from the table pprint_include_names
    and pprint_exclude_names attributes.

    These may be fnmatch unix-style globs.
    

## _get_pprint_include_names.get_matches#if:name_globs {trail}
For None or () use the default

## TableFormatter._get_pprint_size {doc}
Get the output size (number of lines and character width) for Column and
        Table pformat/pprint methods.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default will be determined
        using the ``astropy.table.conf.max_lines`` configuration item. If a
        negative value of ``max_lines`` is supplied then there is no line
        limit applied.

        The same applies for max_width except the configuration item is
        ``astropy.table.conf.max_width``.

        Parameters
        ----------
        max_lines : int or None
            Maximum lines of output (header + data rows)

        max_width : int or None
            Maximum width (characters) output

        Returns
        -------
        max_lines, max_width : int

        

## TableFormatter._get_pprint_size#assign:lines {lead}
Declare to keep static type checker happy.

## TableFormatter._pformat_col {doc}
Return a list of formatted string representation of column values.

        Parameters
        ----------
        max_lines : int
            Maximum lines of output (header + data rows)

        show_name : bool
            Include column name. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include column dtype. Default is False.

        show_length : bool
            Include column length at end.  Default is to show this only
            if the column is not shown completely.

        html : bool
            Output column as HTML

        align : str
            Left/right alignment of columns. Default is '>' (right) for all
            columns. Other allowed values are '<', '^', and '0=' for left,
            centered, and 0-padded, respectively.

        Returns
        -------
        lines : list
            List of lines with formatted column values

        outs : dict
            Dict which is used to pass back additional values
            defined within the iterator.

        

## TableFormatter._pformat_col#assign:outs {trail}
Some values from _pformat_col_iter iterator that are needed here

## TableFormatter._pformat_col#assign:col_strs {lead}
Replace tab and newline with text representations so they display nicely.
Newline in particular is a problem in a multicolumn table.

## TableFormatter._pformat_col#if:html/for:i, col_str in enumerate(col_strs)/if:i == n_header - 1 {lead}
_pformat_col output has a header line '----' which is not needed here

## TableFormatter._pformat_col#if:html/if:n_header > 0/call:col_strs.pop {lead}
Get rid of '---' header line

## TableFormatter._pformat_col#if:html/else {lead}
Now bring all the column string values to the same fixed width

## TableFormatter._pformat_col#if:html/else/for:i in outs["i_centers"] {lead}
Center line header content and generate dashed headerline

## TableFormatter._pformat_col#if:html/else/assign:re_fill_align {lead}
Format columns according to alignment.  `align` arg has precedent, otherwise
use `col.format` if it starts as a legal alignment string.  If neither applies
then right justify.

## TableFormatter._pformat_col#if:html/else/if:align/assign:match {lead}
If there is an align specified then it must match

## TableFormatter._pformat_col#if:html/else/if:align/elif:isinstance(col.info.format, str)/assign:match {lead}
col.info.format need not match, in which case rjust gets used

## TableFormatter._pformat_col#if:html/else/if:match/if:align_char == "="/assign:fill_char {lead}
str.zfill gets used which does not take fill char arg

## TableFormatter._name_and_structure {doc}
Format a column name, including a possible structure.

        Normally, just returns the name, but if it has a structured dtype,
        will add the parts in between square brackets.  E.g.,
        "name [f0, f1]" or "name [f0[sf0, sf1], f1]".
        

## TableFormatter._pformat_col_iter {doc}
Iterator which yields formatted string representation of column values.

        Parameters
        ----------
        max_lines : int
            Maximum lines of output (header + data rows)

        show_name : bool
            Include column name. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        outs : dict
            Must be a dict which is used to pass back additional values
            defined within the iterator.

        show_dtype : bool
            Include column dtype. Default is False.

        show_length : bool
            Include column length at end.  Default is to show this only
            if the column is not shown completely.
        

## TableFormatter._pformat_col_iter#assign:i_centers {trail}
Line indexes where content should be centered

## TableFormatter._pformat_col_iter#if:show_name/assign:col_name {lead}
Get column name (or 'None' if not set)

## TableFormatter._pformat_col_iter#assign:col_format {lead~1}
This block of code is responsible for producing the function that
will format values for this column.  The ``format_func`` function
takes two args (col_format, val) and returns the string-formatted
version.  Some points to understand:

- col_format could itself be the formatting function, so it will
   actually end up being called with itself as the first arg.  In
   this case the function is expected to ignore its first arg.

- auto_format_func is a function that gets called on the first
   column value that is being formatted.  It then determines an
   appropriate formatting function given the actual value to be
   formatted.  This might be deterministic or it might involve
   try/except.  The latter allows for different string formatting
   options like %f or {:5.3f}.  When auto_format_func is called it:

## TableFormatter._pformat_col_iter#assign:col_format {lead~2}
   1. Caches the function in the _format_funcs dict so for subsequent
      values the right function is called right away.
   2. Returns the formatted value.

- possible_string_format_functions is a function that yields a
   succession of functions that might successfully format the
   value.  There is a default, but Mixin methods can override this.
   See Quantity for an example.

- get_auto_format_func() returns a wrapped version of auto_format_func
   with the column id and possible_string_format_functions as
   enclosed variables.

## TableFormatter._pformat_col_iter.format_col_str#if:multidims/if:multidims_all_ones {lead}
Prevents columns like Column(data=[[(1,)],[(2,)]], name='a')
with shape (n,1,...,1) from being printed as if there was
more than one element in a row

## TableFormatter._pformat_col_iter.format_col_str#if:multidims/if:multidims_all_ones/elif:multidims_has_zero/return {lead}
Any zero dimension means there is no data to print

## TableFormatter._pformat_col_iter#for:idx in indices {lead}
Add formatted values if within bounds allowed by max_lines

## TableFormatter._pformat_table {doc}
Return a list of lines for the formatted string representation of
        the table.

        Parameters
        ----------
        max_lines : int or None
            Maximum number of rows to output

        max_width : int or None
            Maximum character width of output

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is to False.

        html : bool
            Format the output as an HTML table. Default is False.

        tableid : str or None
            An ID tag for the table; only used if html is set.  Default is
            "table{id}", where id is the unique integer id of the table object,
            id(table)

        tableclass : str or list of str or None
            CSS classes for the table; only used if html is set.  Default is
            none

        align : str or list or tuple
            Left/right alignment of columns. Default is '>' (right) for all
            columns. Other allowed values are '<', '^', and '0=' for left,
            centered, and 0-padded, respectively. A list of strings can be
            provided for alignment of tables with multiple columns.

        Returns
        -------
        rows : list
            Formatted table as a list of strings

        outs : dict
            Dict which is used to pass back additional values
            defined within the iterator.

        

## TableFormatter._pformat_table#assign:max_lines, max_width {lead}
"Print" all the values into temporary lists by column for subsequent
use and to determine the width

## TableFormatter._pformat_table#assign:n_cols {lead}
Coerce align into a correctly-sized list of alignments (if possible)

## TableFormatter._pformat_table#assign:pprint_include_names {lead}
Process column visibility from table pprint_include_names and
pprint_exclude_names attributes and get the set of columns to show.

## TableFormatter._pformat_table#assign:outs {trail}
Initialize so static type checker is happy

## TableFormatter._pformat_table#assign:n_header {lead}
Use the values for the last column since they are all the same

## TableFormatter._pformat_table#assign:rows {lead}
Now "print" the (already-stringified) column values into a
row-oriented list.

## TableFormatter._pformat_table#if:html/for:i in range(n_rows)/if:i == n_header - 1 {lead}
_pformat_col output has a header line '----' which is not needed here

## TableFormatter._more_tabcol {doc}
Interactive "more" of a table or column.

        Parameters
        ----------
        max_lines : int or None
            Maximum number of rows to output

        max_width : int or None
            Maximum character width of output

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is False.
        

## TableFormatter._more_tabcol#assign:n_header {lead}
Count the header lines

## TableFormatter._more_tabcol#assign:kwargs {lead}
Set up kwargs for pformat call.  Only Table gets max_width.

## TableFormatter._more_tabcol#if:hasattr(tabcol, "columns") {trail}
tabcol is a table

## TableFormatter._more_tabcol#assign:max_lines1, max_width {lead}
If max_lines is None (=> query screen size) then increase by 2.
This is because get_pprint_size leaves 6 extra lines so that in
ipython you normally see the last input line.

## TableFormatter._more_tabcol#assign:inkey {lead}
Set up a function to get a single character on any platform

## TableFormatter._more_tabcol#assign:i0 {trail}
First table/column row to show

## TableFormatter._more_tabcol#while:True/assign:i1 {trail}
Last table/col row to show

## TableFormatter._more_tabcol#while:True/if:showlines {trail}
Don't always show the table (e.g. after help)

## TableFormatter._more_tabcol#while:True/if:showlines/try/except:Exception/pass {trail}
No worries if clear screen call fails

## TableFormatter._more_tabcol#while:True/while:True {lead}
Get a valid key
