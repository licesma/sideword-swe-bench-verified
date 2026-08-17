---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## FastBasic.__init__#if:default_kwargs.get('header_start', 0) is not None and user_kwargs.get('header_start', 0) is None {lead}
Make sure user does not set header_start to None for a reader
that expects a non-None value (i.e. a number >= 0).  This mimics
what happens in the Basic reader.

## FastBasic.__init__#assign:kwargs {lead}
Set up kwargs and copy any user kwargs.  Use deepcopy user kwargs
since they may contain a dict item which would end up as a ref to the
original and get munged later (e.g. in cparser.pyx validation of
fast_reader dict).

## FastBasic.__init__#assign:data_start_default {lead}
If data_start is not specified, start reading
data right after the header line

## FastBasic._read_header#call:self.engine.read_header {lead}
Use the tokenizer by default -- this method
can be overridden for specialized headers

## FastBasic.read {doc}

        Read input data (file-like object, filename, list of strings, or
        single string) into a Table and return the result.
        

## FastBasic.read#assign:fast_reader {lead}
Process fast_reader kwarg, which may or may not exist (though ui.py will always
pass this as a dict with at least 'enable' set).

## FastBasic.read#assign:self.kwargs['fast_reader'] {lead}
Put fast_reader dict back into kwargs.

## FastBasic.make_table {doc}
Actually make the output table give the data and comments.

## FastBasic.check_header#if:self.strict_names/assign:bads {lead}
Impose strict requirements on column names (normally used in guessing)

## FastBasic.check_header#if:self.guessing and len(names) <= 1 {lead}
When guessing require at least two columns

## FastBasic.write {doc}

        Use a fast Cython method to write table data to output,
        where output is a filename or file-like object.
        

## FastBasic._write#call:core._check_multidim_table {lead}
Fast writer supports only 1-d columns

## FastBasic._write#call:write_kwargs.update~2 {lead}
user kwargs take precedence over default kwargs

## FastCsv.write {doc}

        Override the default write method of `FastBasic` to
        output masked values as empty fields.
        

## FastNoHeader.write {doc}

        Override the default writing behavior in `FastBasic` so
        that columns names are not included in output.
        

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
        

## FastRdb._read_header#for:line in tmp.splitlines()/if:not line1 and line.strip() and line.lstrip()[0] != self.comment {lead}
valid non-comment line

## FastRdb._read_header#for:line in tmp.splitlines()/else {trail}
less than 2 lines in table

## FastRdb._read_header#call:self.engine.setup_tokenizer~1 {lead}
Tokenize the two header lines separately.
Each call to self.engine.read_header by default
 - calls _deduplicate_names to ensure unique header_names
 - sets self.names from self.header_names if not provided as kwarg
 - applies self.include_names/exclude_names to self.names.
For parsing the types disable 1+3, but self.names needs to be set.

## FastRdb._read_header#if:types == self.engine.get_names() {lead}
If no kwarg names have been passed, reset to have column names read from header line 1.

## FastRdb._read_header#call:self.engine.read_header~2 {lead}
Get full list of column names prior to applying include/exclude_names,
which have to be applied to the unique name set after deduplicate.

## FastRdb._read_header#if:len(self.engine.get_names()) != len(types) {lead}
If columns have been removed via include/exclude_names, extract matching types.

## FastRdb.write {doc}

        Override the default writing behavior in `FastBasic` to
        output a line with column types after the column name line.
        
