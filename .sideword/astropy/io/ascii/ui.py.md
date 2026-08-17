---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

ui.py:
  Provides the main user functions for reading and writing tables.

:Copyright: Smithsonian Astrophysical Observatory (2010)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## _GUESS {lead}
Default setting for guess parameter in read()

## _probably_html {doc}

    Determine if ``table`` probably contains HTML content.  See PR #3693 and issue
    #3691 for context.
    

## _probably_html#if:not isinstance(table, str)/try/expr:table[0] {lead}
If table is an iterable (list of strings) then take the first
maxchars of these.  Make sure this is something with random
access to exclude a file-like object

## _probably_html#if:isinstance(table, str)/assign:table {lead}
Look for signs of an HTML table in the first maxchars characters

## _probably_html#if:isinstance(table, str)/if:re.match(r'( http[s]? | ftp | file ) :// .+ \.htm[l]?$', table, re.IGNORECASE | re.VERBOSE) {lead}
URL ending in .htm or .html

## _probably_html#if:isinstance(table, str)/if:re.search(r'\.htm[l]?$', table[-5:], re.IGNORECASE) and os.path.exists(table) {lead}
Filename ending in .htm or .html which exists

## _probably_html#if:isinstance(table, str)/if:re.match(r'\s* <! \s* DOCTYPE \s* HTML', table, re.IGNORECASE | re.VERBOSE) {lead}
Table starts with HTML document type declaration

## _probably_html#if:isinstance(table, str)/if:all(re.search(r'< \s* {0} [^>]* >'.format(element), table, re.IGNORECASE | re.VERBOSE) for element in ('table', 'tr', 'td')) {lead}
Look for <TABLE .. >, <TR .. >, <TD .. > tag openers.

## set_guess {doc}

    Set the default value of the ``guess`` parameter for read()

    Parameters
    ----------
    guess : bool
        New default ``guess`` value (e.g., True or False)

    

## get_reader {doc}

    Initialize a table reader allowing for common customizations.  Most of the
    default behavior for various parameters is determined by the Reader class.

    Parameters
    ----------
    Reader : `~astropy.io.ascii.BaseReader`
        Reader class (DEPRECATED). Default is :class:`Basic`.
    Inputter : `~astropy.io.ascii.BaseInputter`
        Inputter class
    Outputter : `~astropy.io.ascii.BaseOutputter`
        Outputter class
    delimiter : str
        Column delimiter string
    comment : str
        Regular expression defining a comment line in table
    quotechar : str
        One-character string to quote fields containing special characters
    header_start : int
        Line index for the header line not counting comment or blank lines.
        A line with only whitespace is considered blank.
    data_start : int
        Line index for the start of data not counting comment or blank lines.
        A line with only whitespace is considered blank.
    data_end : int
        Line index for the end of data not counting comment or blank lines.
        This value can be negative to count from the end.
    converters : dict
        Dictionary of converters.
    data_Splitter : `~astropy.io.ascii.BaseSplitter`
        Splitter class to split data columns.
    header_Splitter : `~astropy.io.ascii.BaseSplitter`
        Splitter class to split header columns.
    names : list
        List of names corresponding to each data column.
    include_names : list, optional
        List of names to include in output.
    exclude_names : list
        List of names to exclude from output (applied after ``include_names``).
    fill_values : dict
        Specification of fill values for bad or missing table values.
    fill_include_names : list
        List of names to include in fill_values.
    fill_exclude_names : list
        List of names to exclude from fill_values (applied after ``fill_include_names``).

    Returns
    -------
    reader : `~astropy.io.ascii.BaseReader` subclass
        ASCII format reader instance
    

## get_reader#if:Reader is None {lead}
This function is a light wrapper around core._get_reader to provide a public interface
with a default Reader.

## read {doc}

    Read the input ``table`` and return the table.  Most of
    the default behavior for various parameters is determined by the Reader
    class.

    Parameters
    ----------
    table : str, file-like, list, pathlib.Path object
        Input table as a file name, file-like object, list of strings,
        single newline-separated string or pathlib.Path object .
    guess : bool
        Try to guess the table format. Defaults to None.
    format : str, `~astropy.io.ascii.BaseReader`
        Input table format
    Inputter : `~astropy.io.ascii.BaseInputter`
        Inputter class
    Outputter : `~astropy.io.ascii.BaseOutputter`
        Outputter class
    delimiter : str
        Column delimiter string
    comment : str
        Regular expression defining a comment line in table
    quotechar : str
        One-character string to quote fields containing special characters
    header_start : int
        Line index for the header line not counting comment or blank lines.
        A line with only whitespace is considered blank.
    data_start : int
        Line index for the start of data not counting comment or blank lines.
        A line with only whitespace is considered blank.
    data_end : int
        Line index for the end of data not counting comment or blank lines.
        This value can be negative to count from the end.
    converters : dict
        Dictionary of converters
    data_Splitter : `~astropy.io.ascii.BaseSplitter`
        Splitter class to split data columns
    header_Splitter : `~astropy.io.ascii.BaseSplitter`
        Splitter class to split header columns
    names : list
        List of names corresponding to each data column
    include_names : list
        List of names to include in output.
    exclude_names : list
        List of names to exclude from output (applied after ``include_names``)
    fill_values : dict
        specification of fill values for bad or missing table values
    fill_include_names : list
        List of names to include in fill_values.
    fill_exclude_names : list
        List of names to exclude from fill_values (applied after ``fill_include_names``)
    fast_reader : bool or dict
        Whether to use the C engine, can also be a dict with options which
        defaults to `False`; parameters for options dict:

        use_fast_converter: bool
            enable faster but slightly imprecise floating point conversion method
        parallel: bool or int
            multiprocessing conversion using ``cpu_count()`` or ``'number'`` processes
        exponent_style: str
            One-character string defining the exponent or ``'Fortran'`` to auto-detect
            Fortran-style scientific notation like ``'3.14159D+00'`` (``'E'``, ``'D'``, ``'Q'``),
            all case-insensitive; default ``'E'``, all other imply ``use_fast_converter``
        chunk_size : int
            If supplied with a value > 0 then read the table in chunks of
            approximately ``chunk_size`` bytes. Default is reading table in one pass.
        chunk_generator : bool
            If True and ``chunk_size > 0`` then return an iterator that returns a
            table for each chunk.  The default is to return a single stacked table
            for all the chunks.

    Reader : `~astropy.io.ascii.BaseReader`
        Reader class (DEPRECATED)
    encoding: str
        Allow to specify encoding to read the file (default= ``None``).

    Returns
    -------
    dat : `~astropy.table.Table` OR <generator>
        Output table

    

## read#assign:kwargs {lead}
Downstream readers might munge kwargs

## read#assign:fast_reader {lead}
Convert fast_reader into a dict if not already and make sure 'enable'
key is available.

## read#assign:new_kwargs {lead}
If an Outputter is supplied in kwargs that will take precedence.

## read#if:'Outputter' in kwargs {trail}
user specified Outputter, not supported for fast reading

## read#assign:Reader {lead}
Get the Reader class based on possible format and Reader kwarg inputs.

## read#if:'format' in new_kwargs {lead}
Remove format keyword if there, this is only allowed in read() not get_reader()

## read#if:guess/assign:new_kwargs['guess_html'] {lead}
If ``table`` is probably an HTML file then tell guess function to add
the HTML reader at the top of the guess list.  This is in response to
issue #3691 (and others) where libxml can segfault on a long non-HTML
file, thus prompting removal of the HTML reader from the default
guess list.

## read#if:guess/if:'readme' not in new_kwargs {lead}
If `table` is a filename or readable file object then read in the
file now.  This prevents problems in Python 3 with the file object
getting closed or left at the file end.  See #3132, #3013, #3109,
\#2001.  If a `readme` arg was passed that implies CDS format, in
which case the original `table` as the data filename must be left
intact.

## read#if:guess/if:'readme' not in new_kwargs/try/except:ValueError {trail}
unreadable or invalid binary file

## read#if:guess/if:'readme' not in new_kwargs/try/else/if:not re.search(r'[\r\n]', table) {lead}
Ensure that `table` has at least one \r or \n in it
so that the core.BaseInputter test of
('\n' not in table and '\r' not in table)
will fail and so `table` cannot be interpreted there
as a filename.  See #4160.

## read#if:guess/if:'readme' not in new_kwargs/try/else/if:not new_kwargs['guess_html'] {lead}
If the table got successfully read then look at the content
to see if is probably HTML, but only if it wasn't already
identified as HTML based on the filename.

## read#if:guess/assign:dat {lead}
Get the table from guess in ``dat``.  If ``dat`` comes back as None
then there was just one set of kwargs in the guess list so fall
through below to the non-guess way so that any problems result in a
more useful traceback.

## read#if:not guess/if:fast_reader['enable'] and 'fast_{0}'.format(format) in core.FAST_CLASSES {lead}
Try the fast reader version of `format` first if applicable.  Note that
if user specified a fast format (e.g. format='fast_basic') this test
will fail and the else-clause below will be used.

## read#if:not guess/if:fast_reader['enable'] and 'fast_{0}'.format(format) in core.FAST_CLASSES/try/except:(core.ParameterError, cparser.CParserError, UnicodeEncodeError)/if:fast_reader['enable'] == 'force' {lead}
special testing value to avoid falling back on the slow reader

## read#if:not guess/if:fast_reader['enable'] and 'fast_{0}'.format(format) in core.FAST_CLASSES/try/except:(core.ParameterError, cparser.CParserError, UnicodeEncodeError)/assign:dat {lead}
If the fast reader doesn't work, try the slow version

## _guess {doc}

    Try to read the table using various sets of keyword args.  Start with the
    standard guess list and filter to make it unique and consistent with
    user-supplied read keyword args.  Finally, if none of those work then
    try the original user-supplied keyword args.

    Parameters
    ----------
    table : str, file-like, list
        Input table as a file name, file-like object, list of strings, or
        single newline-separated string.
    read_kwargs : dict
        Keyword arguments from user to be supplied to reader
    format : str
        Table format
    fast_reader : dict
        Options for the C engine fast reader.  See read() function for details.

    Returns
    -------
    dat : `~astropy.table.Table` or None
        Output table or None if only one guess format was available
    

## _guess#assign:failed_kwargs {lead}
Keep a trace of all failed guesses kwarg

## _guess#assign:full_list_guess {lead}
Get an ordered list of read() keyword arg dicts that will be cycled
through in order to guess the format.

## _guess#if:fast_reader['enable'] and format is not None and 'fast_{0}'.format(format) in core.FAST_CLASSES {lead}
If a fast version of the reader is available, try that before the slow version

## _guess#assign:filtered_guess_kwargs {lead}
Filter the full guess list so that each entry is consistent with user kwarg inputs.
This also removes any duplicates from the list.

## _guess#for:guess_kwargs in full_list_guess/if:fast_reader['enable'] is False and guess_kwargs['Reader'] in core.FAST_CLASSES.values() {lead}
If user specified slow reader then skip all fast readers

## _guess#for:guess_kwargs in full_list_guess/if:fast_reader['enable'] == 'force' and guess_kwargs['Reader'] not in core.FAST_CLASSES.values() {lead}
If user required a fast reader then skip all non-fast readers

## _guess#for:guess_kwargs in full_list_guess/assign:guess_kwargs_ok {trail}
guess_kwargs are consistent with user_kwargs?

## _guess#for:guess_kwargs in full_list_guess/for:key, val in read_kwargs.items()/if:key not in guess_kwargs {lead}
Do guess_kwargs.update(read_kwargs) except that if guess_args has
a conflicting key/val pair then skip this guess entirely.

## _guess#for:guess_kwargs in full_list_guess/if:not guess_kwargs_ok/continue {lead}
User-supplied kwarg is inconsistent with the guess-supplied kwarg, e.g.
user supplies delimiter="|" but the guess wants to try delimiter=" ",
so skip the guess entirely.

## _guess#for:guess_kwargs in full_list_guess/if:guess_kwargs not in filtered_guess_kwargs {lead}
Add the guess_kwargs to filtered list only if it is not already there.

## _guess#if:len(filtered_guess_kwargs) <= 1 {lead}
If there are not at least two formats to guess then return no table
(None) to indicate that guessing did not occur.  In that case the
non-guess read() will occur and any problems will result in a more useful
traceback.

## _guess#assign:guess_exception_classes {lead}
Define whitelist of exceptions that are expected from readers when
processing invalid inputs.  Note that OSError must fall through here
so one cannot simply catch any exception.

## _guess#for:guess_kwargs in filtered_guess_kwargs {lead}
Now cycle through each possible reader and associated keyword arguments.
Try to read the table using those args, and if an exception occurs then
keep track of the failed guess and move on.

## _guess#for:guess_kwargs in filtered_guess_kwargs/try/if:'Reader' not in read_kwargs {lead}
If guessing will try all Readers then use strict req'ts on column names

## _guess#for:guess_kwargs in filtered_guess_kwargs/else/try {lead}
Failed all guesses, try the original read_kwargs without column requirements

## _get_guess_kwargs_list {doc}

    Get the full list of reader keyword argument dicts that are the basis
    for the format guessing process.  The returned full list will then be:

    - Filtered to be consistent with user-supplied kwargs
    - Cleaned to have only unique entries
    - Used one by one to try reading the input table

    Note that the order of the guess list has been tuned over years of usage.
    Maintainers need to be very careful about any adjustments as the
    reasoning may not be immediately evident in all cases.

    This list can (and usually does) include duplicates.  This is a result
    of the order tuning, but these duplicates get removed later.

    Parameters
    ----------
    read_kwargs : dict
       User-supplied read keyword args

    Returns
    -------
    guess_kwargs_list : list
        List of read format keyword arg dicts
    

## _get_guess_kwargs_list#if:read_kwargs.pop('guess_html', None) {lead}
If the table is probably HTML based on some heuristics then start with the
HTML reader.

## _get_guess_kwargs_list#if:HAS_YAML {lead}
Start with ECSV because an ECSV file will be read by Basic.  This format
has very specific header requirements and fails out quickly.

## _get_guess_kwargs_list#if:len(read_kwargs) > 0 {lead}
Now try readers that accept the common arguments with the input arguments
(Unless there are not arguments - we try that in the next step anyway.)
FixedWidthTwoLine would also be read by Basic, so it needs to come first.

## _get_guess_kwargs_list#call:guess_kwargs_list.extend {lead}
Then try a list of readers with default arguments

## _get_guess_kwargs_list#for:Reader in (fastbasic.FastCommentedHeader, basic.CommentedHeader, fastbasic.FastBasic, basic.Basic, fastbasic.FastNoHeader, basic.NoHeader) {lead}
Cycle through the basic-style readers using all combinations of delimiter
and quotechar.

## _read_in_chunks {doc}

    For fast_reader read the ``table`` in chunks and vstack to create
    a single table, OR return a generator of chunk tables.
    

## _read_in_chunks#assign:fast_reader['parallel'] {trail}
No parallel with chunks

## _read_in_chunks#assign:out_cols~1 {lead}
Numpy won't allow resizing the original so make a copy here.

## _read_in_chunks#for:tbl in tbl_chunks/assign:masked {post}
Concatenate current column data and new column data

## _read_in_chunks#for:tbl in tbl_chunks/for:name, col in tbl.columns.items()/assign:col1, col2 {lead}
If one of the inputs is string-like and the other is not, then
convert the non-string to a string.  In a perfect world this would
be handled by numpy, but as of numpy 1.13 this results in a string
dtype that is too long (https://github.com/numpy/numpy/issues/10062).

## _read_in_chunks#for:tbl in tbl_chunks/for:name, col in tbl.columns.items()/assign:concatenate {lead}
Choose either masked or normal concatenation

## _read_in_chunks#assign:out_cols~2 {lead}
Make final table from numpy arrays, converting dict to list

## _read_in_chunks_generator {doc}

    For fast_reader read the ``table`` in chunks and return a generator
    of tables for each chunk.
    

## _read_in_chunks_generator.passthrough_fileobj {doc}
Stub for get_readable_fileobj, which does not seem to work in Py3
        for input File-like object, see #6460

## _read_in_chunks_generator#if:isinstance(table, str) and ('\n' in table or '\r' in table) {lead~1}
Set up to coerce `table` input into a readable file object by selecting
an appropriate function.

## _read_in_chunks_generator#if:isinstance(table, str) and ('\n' in table or '\r' in table) {lead~2}
Convert table-as-string to a File object.  Finding a newline implies
that the string is not a filename.

## _read_in_chunks_generator#if:isinstance(table, str) and ('\n' in table or '\r' in table)/else/assign:fileobj_context {lead}
string filename or pathlib

## _read_in_chunks_generator#assign:kwargs['fast_reader']['return_header_chars'] {lead}
Set up for iterating over chunks

## _read_in_chunks_generator#assign:header {trail}
Table header (up to start of data)

## _read_in_chunks_generator#assign:prev_chunk_chars {trail}
Chars from previous chunk after last newline

## _read_in_chunks_generator#assign:first_chunk {trail}
True for the first chunk, False afterward

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/assign:final_chunk {lead}
Got fewer chars than requested, must be end of file

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/if:final_chunk and not re.search(r'\S', chunk) {lead}
If this is the last chunk and there is only whitespace then break

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/for:idx in range(len(chunk) - 1, -1, -1) {lead}
Step backwards from last character in chunk and find first newline

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/assign:complete_chunk {lead}
Stick on the header to the chunk part up to (and including) the
last newline.  Make sure the small strings are concatenated first.

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/assign:tbl {lead}
Now read the chunk as a complete table

## _read_in_chunks_generator#with:fileobj_context(table, encoding=kwargs.get('encoding'))/while:True/if:first_chunk {lead}
For the first chunk pop the meta key which contains the header
characters (everything up to the start of data) then fix kwargs
so it doesn't return that in meta any more.

## get_writer {doc}

    Initialize a table writer allowing for common customizations.  Most of the
    default behavior for various parameters is determined by the Writer class.

    Parameters
    ----------
    Writer : ``Writer``
        Writer class (DEPRECATED). Defaults to :class:`Basic`.
    delimiter : str
        Column delimiter string
    comment : str
        String defining a comment line in table
    quotechar : str
        One-character string to quote fields containing special characters
    formats : dict
        Dictionary of format specifiers or formatting functions
    strip_whitespace : bool
        Strip surrounding whitespace from column values.
    names : list
        List of names corresponding to each data column
    include_names : list
        List of names to include in output.
    exclude_names : list
        List of names to exclude from output (applied after ``include_names``)
    fast_writer : bool
        Whether to use the fast Cython writer.

    Returns
    -------
    writer : `~astropy.io.ascii.BaseReader` subclass
        ASCII format writer instance
    

## get_writer#if:isinstance(writer, (basic.CommentedHeader, fastbasic.FastCommentedHeader)) and not isinstance(kwargs.get('comment', ''), str) {lead}
Handle the corner case of wanting to disable writing table comments for the
commented_header format.  This format *requires* a string for `write_comment`
because that is used for the header column row, so it is not possible to
set the input `comment` to None.  Without adding a new keyword or assuming
a default comment character, there is no other option but to tell user to
simply remove the meta['comments'].

## write {doc}
Write the input ``table`` to ``filename``.  Most of the default behavior
    for various parameters is determined by the Writer class.

    Parameters
    ----------
    table : `~astropy.io.ascii.BaseReader`, array_like, str, file_like, list
        Input table as a Reader object, Numpy struct array, file name,
        file-like object, list of strings, or single newline-separated string.
    output : str, file_like
        Output [filename, file-like object]. Defaults to``sys.stdout``.
    format : str
        Output table format. Defaults to 'basic'.
    delimiter : str
        Column delimiter string
    comment : str
        String defining a comment line in table
    quotechar : str
        One-character string to quote fields containing special characters
    formats : dict
        Dictionary of format specifiers or formatting functions
    strip_whitespace : bool
        Strip surrounding whitespace from column values.
    names : list
        List of names corresponding to each data column
    include_names : list
        List of names to include in output.
    exclude_names : list
        List of names to exclude from output (applied after ``include_names``)
    fast_writer : bool
        Whether to use the fast Cython writer.
    overwrite : bool
        If ``overwrite=None`` (default) and the file exists, then a
        warning will be issued. In a future release this will instead
        generate an exception. If ``overwrite=False`` and the file
        exists, then an exception is raised.
        This parameter is ignored when the ``output`` arg is not a string
        (e.g., a file object).
    Writer : ``Writer``
        Writer class (DEPRECATED).

    

## write#assign:outstr {lead}
Write the lines to output

## get_read_trace {doc}

    Return a traceback of the attempted read formats for the last call to
    `~astropy.io.ascii.read` where guessing was enabled.  This is primarily for
    debugging.

    The return value is a list of dicts, where each dict includes the keyword
    args ``kwargs`` used in the read call and the returned ``status``.

    Returns
    -------
    trace : list of dicts
       Ordered list of format guesses and status
    
