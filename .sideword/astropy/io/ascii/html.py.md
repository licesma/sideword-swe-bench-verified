---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
An extensible HTML table reader and writer.

html.py:
  Classes to read and write HTML tables

`BeautifulSoup <http://www.crummy.com/software/BeautifulSoup/>`_
must be installed to read HTML tables.


## SoupString {doc}

    Allows for strings to hold BeautifulSoup data.
    

## ListWriter {doc}

    Allows for XMLWriter to write to a list instead of a file.
    

## identify_table {doc}

    Checks whether the given BeautifulSoup tag is the table
    the user intends to process.
    

## identify_table#if:soup is None or soup.name != 'table'/return {trail}
Tag is not a <table>

## identify_table#return {lead}
Return False if an invalid parameter is given

## HTMLInputter {doc}

    Input lines of HTML in a valid form.

    This requires `BeautifulSoup
        <http://www.crummy.com/software/BeautifulSoup/>`_ to be installed.
    

## HTMLInputter.process_lines {doc}

        Convert the given input into a list of SoupString rows
        for further processing.
        

## HTMLInputter.process_lines#if:'parser' not in self.html/with:warnings.catch_warnings()/call:warnings.filterwarnings {lead}
Ignore bs4 parser warning #4550.

## HTMLInputter.process_lines#if:'parser' not in self.html/else {trail}
use a custom backend parser

## HTMLInputter.process_lines#for:i, possible_table in enumerate(tables)/if:identify_table(possible_table, self.html, i + 1)/assign:table {trail}
Find the correct table

## HTMLInputter.process_lines#assign:soup_list {lead}
Get all table rows

## HTMLSplitter {doc}

    Split HTML table data.
    

## HTMLSplitter.__call__ {doc}

        Return HTML data from lines as a generator.
        

## HTMLSplitter.__call__#for:line in lines/if:header_elements/yield {lead}
Return multicolumns as tuples for HTMLHeader handling

## HTMLOutputter {doc}

    Output the HTML data as an ``astropy.table.Table`` object.

    This subclass allows for the final table to contain
    multidimensional columns (defined using the colspan attribute
    of <th>).
    

## HTMLOutputter.__call__ {doc}

        Process the data in multidimensional columns.
        

## HTMLOutputter.__call__#while:col_num < len(cols)/if:hasattr(col, 'colspan')/assign:span_cols {lead}
Join elements of spanned columns together into list of tuples

## HTMLHeader.start_line {doc}

        Return the line number at which header data begins.
        

## HTMLHeader._set_cols_from_names {doc}

        Set columns from header names, handling multicolumns appropriately.
        

## HTMLHeader._set_cols_from_names#for:name in self.names/if:isinstance(name, tuple)/for:i in range(1, int(name[1]))/call:self.cols.append {lead}
Add dummy columns

## HTMLData.start_line {doc}

        Return the line number at which table data begins.
        

## HTMLData.end_line {doc}

        Return the line number at which table data ends.
        

## HTML {doc}
Read and write HTML tables.

    In order to customize input and output, a dict of parameters may
    be passed to this class holding specific customizations.

    **htmldict** : Dictionary of parameters for HTML input/output.

        * css : Customized styling
            If present, this parameter will be included in a <style>
            tag and will define stylistic attributes of the output.

        * table_id : ID for the input table
            If a string, this defines the HTML id of the table to be processed.
            If an integer, this specifies the index of the input table in the
            available tables. Unless this parameter is given, the reader will
            use the first table found in the input file.

        * multicol : Use multi-dimensional columns for output
            The writer will output tuples as elements of multi-dimensional
            columns if this parameter is true, and if not then it will
            use the syntax 1.36583e-13 .. 1.36583e-13 for output. If not
            present, this parameter will be true by default.

        * raw_html_cols : column name or list of names with raw HTML content
            This allows one to include raw HTML content in the column output,
            for instance to include link references in a table.  This option
            requires that the bleach package be installed.  Only whitelisted
            tags are allowed through for security reasons (see the
            raw_html_clean_kwargs arg).

        * raw_html_clean_kwargs : dict of keyword args controlling HTML cleaning
            Raw HTML will be cleaned to prevent unsafe HTML from ending up in
            the table output.  This is done by calling ``bleach.clean(data,
            **raw_html_clean_kwargs)``.  For details on the available options
            (e.g. tag whitelist) see:
            http://bleach.readthedocs.io/en/latest/clean.html

        * parser : Specific HTML parsing library to use
            If specified, this specifies which HTML parsing library
            BeautifulSoup should use as a backend. The options to choose
            from are 'html.parser' (the standard library parser), 'lxml'
            (the recommended parser), 'xml' (lxml's XML parser), and
            'html5lib'. html5lib is a highly lenient parser and therefore
            might work correctly for unusual input if a different parser
            fails.

        * jsfiles : list of js files to include when writing table.

        * cssfiles : list of css files to include when writing table.

        * js : js script to include in the body when writing table.

        * table_class : css class for the table

    

## HTML.__init__ {doc}

        Initialize classes for HTML reading and writing.
        

## HTML.read {doc}

        Read the ``table`` in HTML format and return a resulting ``Table``.
        

## HTML.write {doc}

        Return data in ``table`` converted to HTML as a list of strings.
        

## HTML.write#assign:raw_html_cols {lead}
Set HTML escaping to False for any column in the raw_html_cols input

## HTML.write#if:isinstance(raw_html_cols, str)/assign:raw_html_cols/item:raw_html_cols {trail}
Allow for a single string as input

## HTML.write#assign:raw_html_clean_kwargs {lead}
Kwargs that get passed on to bleach.clean() if that is available.

## HTML.write#assign:w {lead}
Use XMLWriter to output HTML to lines

## HTML.write#with:w.tag('html')/with:w.tag('head')/with:w.tag('meta', attrib={'charset': 'utf-8'}) {lead}
Declare encoding and set CSS style for table

## HTML.write#with:w.tag('html')/with:w.tag('head')/if:'jsfiles' in self.html/for:filename in self.html['jsfiles']/with:w.tag('script', src=filename)/call:w.data/arg:'' {trail}
need this instead of pass to get <script></script>

## HTML.write#with:w.tag('html')/with:w.tag('body')/with:w.tag('table', id=html_table_id, attrib=attrib)/with:w.tag('thead')/with:w.tag('tr')/for:col in cols/if:len(col.shape) > 1 and self.html['multicol']/call:w.start {lead}
Set colspan attribute for multicolumns

## HTML.write#with:w.tag('html')/with:w.tag('body')/with:w.tag('table', id=html_table_id, attrib=attrib)/with:w.tag('thead')/for:col, col_escaped in zip(cols, cols_escaped)/if:len(col.shape) > 1 and self.html['multicol']/for:i in range(span)/assign:new_col {lead}
Split up multicolumns into separate columns

## HTML.write#with:w.tag('html')/with:w.tag('body')/with:w.tag('table', id=html_table_id, attrib=attrib)/for:row in zip(*col_str_iters)/with:w.tag('tr')/for:el, col_escaped in zip(row, new_cols_escaped)/assign:method {lead}
Potentially disable HTML escaping for column

## HTML.write#return {lead}
Fixes XMLWriter's insertion of unwanted line breaks

## HTML.fill_values {doc}

        Return an iterator of the values with replacements based on fill_values
        

## HTML.fill_values#assign:is_masked_column {lead}
check if the col is a masked column and has fill values
