---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible ASCII table reader and writer.

cds.py:
  Classes to read CDS / Vizier table format

:Copyright: Smithsonian Astrophysical Observatory (2011)
:Author: Tom Aldcroft (aldcroft@head.cfa.harvard.edu)


## CdsHeader.get_cols {doc}

        Initialize the header Column objects from the table ``lines`` for a CDS/MRT
        header.

        Parameters
        ----------
        lines : list
            List of table lines

        

## CdsHeader.get_cols#if:self.readme and self.data.table_name {lead}
Read header block for the table ``self.data.table_name`` from the read
me file ``self.readme``.

## CdsHeader.get_cols#if:self.readme and self.data.table_name/assign:lines {lead}
Header info is not in data lines but in a separate file.

## CdsHeader.get_cols#if:self.readme and self.data.table_name/for:line in f/if:in_header/else/if:match/assign:names {lead}
Split 'name' in case in contains multiple files

## CdsHeader.get_cols#if:self.readme and self.data.table_name/for:line in f/if:in_header/else/if:match/for:pattern in names {lead}
Iterate on names to find if one matches the tablename
including wildcards.

## CdsHeader.get_cols#for:i_col_def, line in enumerate(lines)/if:re.match(r'Byte-by-byte Description', line, re.IGNORECASE)/elif:found_line {trail}
First line after list of file descriptions

## CdsHeader.get_cols#for:i_col_def, line in enumerate(lines)/if:re.match(r'Byte-by-byte Description', line, re.IGNORECASE)/elif:found_line/assign:i_col_def {trail}
Set i_col_def to last description line

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/if:unit == '---'/assign:col.unit {trail}
"---" is the marker for no unit in CDS/MRT table

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~1}
Matches limits specifier (eg [])

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~2}
that may or may not be present

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~3}
Matches '?' directly

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~4}
Matches to nullval if and only

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~5}
if '=' is present

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~6}
Matches to order specifier:

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {lead~7}
('+', '-', '+=', '-=')

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {trail}
Matches description text even

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/assign:match/arg:r'(?P<limits>[\[\]] \S* [\[\]])?' r'\?' r'((?P<equal>=)(?P<nullval> \S*))?' r'(?P<order>[-+]?[=]?)' r'(\s* (?P<descriptiontext> \S.*))?' {post}
even if no whitespace is
present after '?'

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/if:match/if:match.group('nullval') == '-'/for:i in [1, 2, 3, 4] {lead}
CDS/MRT tables can use -, --, ---, or ---- to mark missing values
see https://github.com/astropy/astropy/issues/1335

## CdsHeader.get_cols#for:line in itertools.islice(lines, i_col_def + 4, None)/if:match/else {trail}
could be a continuation of the previous col's description

## CdsData {doc}
CDS table data reader
    

## CdsData.process_lines {doc}
Skip over CDS/MRT header by finding the last section delimiter

## CdsData.process_lines#if:self.header.readme and self.table_name {lead}
If the header has a ReadMe and data has a filename
then no need to skip, as the data lines do not have header
info. The ``read`` method adds the table_name to the ``data``
attribute.

## Cds.write {doc}
Not available for the CDS class (raises NotImplementedError)

## Cds.read#if:self.data.start_line == 'guess' {lead}
If the read kwarg `data_start` is 'guess' then the table may have extraneous
lines between the end of the header and the beginning of data.

## Cds.read#if:self.data.start_line == 'guess'/with:suppress(TypeError) {lead}
Replicate the first part of BaseReader.read up to the point where
the table lines are initially read in.

## Cds.read#if:self.data.start_line == 'guess'/with:suppress(TypeError)/if:os.linesep not in table + '' {lead}
For strings only

## Cds.read#if:self.data.start_line == 'guess'/assign:lines {lead}
Get a list of the lines (rows) in the table

## Cds.read#if:self.data.start_line == 'guess'/for:data_start in range(len(lines)) {lead}
Now try increasing data.start_line by one until the table reads successfully.
For efficiency use the in-memory list of lines instead of `table`, which
could be a file.
