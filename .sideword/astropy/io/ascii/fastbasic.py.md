---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## FastBasic {doc}

    This class is intended to handle the same format addressed by the
    ordinary :class:`Basic` writer, but it acts as a wrapper for underlying C
    code and is therefore much faster. Unlike the other ASCII readers and
    writers, this class is not very extensible and is restricted
    by optimization requirements.
    

## FastBasic.__init__#if:default_kwargs.get('header_start', 0) is not None and user_kwargs.get('header_start', 0) is None {lead}
Make sure user does not set header_start to None for a reader
that expects a non-None value (i.e. a number >= 0).  This mimics
what happens in the Basic reader.

## FastBasic.__init__#call:kwargs.update/arg:user_kwargs {trail}
user kwargs take precedence over defaults

## FastBasic.__init__#assign:data_start_default {lead}
If data_start is not specified, start reading
data right after the header line

## FastBasic._read_header#call:self.engine.read_header {lead}
Use the tokenizer by default -- this method
can be overridden for specialized headers

## FastBasic.read {doc}

        Read input data (file-like object, filename, list of strings, or
        single string) into a Table and return the result.
        

## FastBasic.make_table {doc}
Actually make the output table give the data and comments.

## FastBasic.check_header#if:self.strict_names/assign:bads {lead}
Impose strict requirements on column names (normally used in guessing)

## FastBasic.check_header#if:self.guessing and len(names) <= 1 {lead}
When guessing require at least two columns

## FastBasic.write {doc}

        Use a fast Cython method to write table data to output,
        where output is a filename or file-like object.
        

## FastBasic._write#call:write_kwargs.update~2 {lead}
user kwargs take precedence over default kwargs

## FastCsv {doc}

    A faster version of the ordinary :class:`Csv` writer that uses the
    optimized C parsing engine. Note that this reader will append empty
    field values to the end of any row with not enough columns, while
    :class:`FastBasic` simply raises an error.
    

## FastCsv.write {doc}

        Override the default write method of `FastBasic` to
        output masked values as empty fields.
        

## FastTab {doc}

    A faster version of the ordinary :class:`Tab` reader that uses
    the optimized C parsing engine.
    

## FastNoHeader {doc}

    This class uses the fast C engine to read tables with no header line. If
    the names parameter is unspecified, the columns will be autonamed with
    "col{}".
    

## FastNoHeader.write {doc}

        Override the default writing behavior in `FastBasic` so
        that columns names are not included in output.
        

## FastCommentedHeader {doc}

    A faster version of the :class:`CommentedHeader` reader, which looks for
    column names in a commented line. ``header_start`` denotes the index of
    the header line among all commented lines and is 0 by default.
    

## FastCommentedHeader.__init__#if:'data_start' not in kwargs {lead}
Mimic CommentedHeader's behavior in which data_start
is relative to header_start if unspecified; see #2692

## FastCommentedHeader.make_table {doc}

        Actually make the output table give the data and comments.  This is
        slightly different from the base FastBasic method in the way comments
        are handled.
        

## FastCommentedHeader._read_header#for:line in tmp.splitlines()/if:line and line[0] == self.comment {trail}
line begins with a comment

## FastCommentedHeader.write {doc}

        Override the default writing behavior in `FastBasic` so
        that column names are commented.
        

## FastRdb {doc}

    A faster version of the :class:`Rdb` reader. This format is similar to
    tab-delimited, but it also contains a header line after the column
    name line denoting the type of each column (N for numeric, S for string).
    

## FastRdb._read_header#for:line in tmp.splitlines()/if:not line1 and line.strip() and line.lstrip()[0] != self.comment {lead}
valid non-comment line

## FastRdb._read_header#for:line in tmp.splitlines()/else {trail}
less than 2 lines in table

## FastRdb._read_header#call:self.engine.setup_tokenizer~1 {lead}
tokenize the two header lines separately

## FastRdb.write {doc}

        Override the default writing behavior in `FastBasic` to
        output a line with column types after the column name line.
        
