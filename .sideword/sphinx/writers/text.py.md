---
style: plain
---

## <module> {doc}
Custom docutils writer for plain text.

## Cell {doc}
Represents a cell in a table.
    It can span multiple columns or multiple lines.
    

## Table {doc}
Represents a table, handling cells that can span multiple lines
    or rows, like::

       +-----------+-----+
       | AAA       | BBB |
       +-----+-----+     |
       |     | XXX |     |
       |     +-----+-----+
       | DDD | CCC       |
       +-----+-----------+

    This class can be used in two ways, either:

    - With absolute positions: call ``table[line, col] = Cell(...)``,
      this overwrites any existing cell(s) at these positions.

    - With relative positions: call the ``add_row()`` and
      ``add_cell(Cell(...))`` as needed.

    Cells spanning multiple rows or multiple columns (having a
    colspan or rowspan greater than one) are automatically referenced
    by all the table cells they cover. This is a useful
    representation as we can simply check
    ``if self[x, y] is self[x, y+1]`` to recognize a rowspan.

    Colwidth is not automatically computed, it has to be given, either
    at construction time, or during the table construction.

    Example usage::

       table = Table([6, 6])
       table.add_cell(Cell("foo"))
       table.add_cell(Cell("bar"))
       table.set_separator()
       table.add_row()
       table.add_cell(Cell("FOO"))
       table.add_cell(Cell("BAR"))
       print(table)
       +--------+--------+
       | foo    | bar    |
       |========|========|
       | FOO    | BAR    |
       +--------+--------+

    

## Table.add_row {doc}
Add a row to the table, to use with ``add_cell()``.  It is not needed
        to call ``add_row()`` before the first ``add_cell()``.
        

## Table.set_separator {doc}
Sets the separator below the current line.

## Table.add_cell {doc}
Add a cell to the current line, to use with ``add_row()``.  To add
        a cell spanning multiple lines or rows, simply set the
        ``cell.colspan`` or ``cell.rowspan`` BEFORE inserting it into
        the table.
        

## Table.cell_width {doc}
Give the cell width, according to the given source (either
        ``self.colwidth`` or ``self.measured_widths``).
        This takes into account cells spanning multiple columns.
        

## Table.rewrap {doc}
Call ``cell.wrap()`` on all cells, and measure each column width
        after wrapping (result written in ``self.measured_widths``).
        

## Table.physical_lines_for_line {doc}
For a given line, compute the number of physical lines it spans
        due to text wrapping.
        

## Table.__str__.writesep {doc}
Called on the line *before* lineno.
            Called with no *lineno* for the last sep.
            

## TextWrapper {doc}
Custom subclass that uses a different word separator regex.

## TextWrapper.wordsep_re#arg:r'(\s+|' r'(?<=\s)(?::[a-z-]+:)?`\S+|' r'[^\s\w]*\w+[a-zA-Z]-(?=\w+[a-zA-Z])|' r'(?<=[\w\!\"\'\&\.\,\?])-{2,}(?=\w))' {lead~1}
any whitespace

## TextWrapper.wordsep_re#arg:r'(\s+|' r'(?<=\s)(?::[a-z-]+:)?`\S+|' r'[^\s\w]*\w+[a-zA-Z]-(?=\w+[a-zA-Z])|' r'(?<=[\w\!\"\'\&\.\,\?])-{2,}(?=\w))' {lead~2}
interpreted text start

## TextWrapper.wordsep_re#arg:r'(\s+|' r'(?<=\s)(?::[a-z-]+:)?`\S+|' r'[^\s\w]*\w+[a-zA-Z]-(?=\w+[a-zA-Z])|' r'(?<=[\w\!\"\'\&\.\,\?])-{2,}(?=\w))' {lead~3}
hyphenated words

## TextWrapper.wordsep_re#arg:r'(\s+|' r'(?<=\s)(?::[a-z-]+:)?`\S+|' r'[^\s\w]*\w+[a-zA-Z]-(?=\w+[a-zA-Z])|' r'(?<=[\w\!\"\'\&\.\,\?])-{2,}(?=\w))' {trail}
em-dash

## TextWrapper._wrap_chunks {doc}
_wrap_chunks(chunks : [string]) -> [string]

        The original _wrap_chunks uses len() to calculate width.
        This method respects wide/fullwidth characters for width adjustment.
        

## TextWrapper._break_word {doc}
_break_word(word : string, space_left : int) -> (string, string)

        Break line by unicode width instead of len(word).
        

## TextWrapper._split {doc}
_split(text : string) -> [string]

        Override original method that only split by 'wordsep_re'.
        This '_split' splits wide-characters into chunks by one character.
        

## TextWrapper._handle_long_word {doc}
_handle_long_word(chunks : [string],
                             cur_line : [string],
                             cur_len : int, width : int)

        Override original method for using self._break_word() instead of slice.
        

## TextTranslator.end_state#if:first is not None and result/assign:newindent {lead}
insert prefix into first line (ex. *, [1], See also, etc.)

## TextTranslator.body#arg:line and (' ' * indent + line) for indent, lines in self.states[0] for line in lines {post}
XXX header/footer?

## TextTranslator.depart_title#if:len(self.states) == 2 and len(self.states[-1]) == 0/call:title.pop {lead}
remove an empty line before title if it is first section title in the document

## TextTranslator.visit_desc {lead~1}
\############################################################
Domain-specific object descriptions
\############################################################

## TextTranslator.visit_desc {lead~2}
Top-level nodes
\################

## TextTranslator.depart_desc_signature#call:self.end_state {lead}
XXX: wrap signatures in a way that makes sense

## TextTranslator.visit_desc_name {lead}
Nodes for high-level structure in signatures
\#############################################

## TextTranslator.list_is_required_param {lead}
Counts as what we call a parameter group are either a required parameter, or a
set of contiguous optional ones.

## TextTranslator.visit_desc_optional#if:self.multi_line_parameter_list/if:self.is_first_param {lead}
If the first parameter is optional, start a new line and open the bracket.

## TextTranslator.visit_desc_optional#if:self.multi_line_parameter_list/if:self.is_first_param/elif:self.required_params_left {lead}
Else, if there remains at least one required parameter, append the
parameter separator, open a new bracket, and end the line.

## TextTranslator.visit_desc_optional#if:self.multi_line_parameter_list/if:self.is_first_param/else {lead}
Else, open a new bracket, append the parameter separator, and end the
line.

## TextTranslator.depart_desc_optional#if:self.multi_line_parameter_list/if:self.optional_param_level == self.max_optional_param_level - 1 {lead}
If it's the first time we go down one level, add the separator before the
bracket.

## TextTranslator.depart_desc_optional#if:self.multi_line_parameter_list/if:self.optional_param_level == 0 {lead}
End the line if we have just closed the last bracket of this group of
optional parameters.

## TextTranslator.visit_figure {lead}
\#############################################

## TextTranslator.visit_option_list {lead}
XXX: option list could use some better styling

## TextTranslator.visit_list_item#if:self.list_counter[-1] == -1/call:self.new_state {lead}
bullet list

## TextTranslator.visit_list_item#if:self.list_counter[-1] == -1/elif:self.list_counter[-1] == -2/pass {lead}
definition list

## TextTranslator.visit_list_item#if:self.list_counter[-1] == -1/else/assign:self.list_counter[-1] {lead}
enumerated list

## TextTranslator._depart_admonition#if:len(self.states[-1]) == 1 and self.states[-1][0][0] == 0 and MAXWIDTH - indent >= sum(len(s) for s in self.states[-1][0][1])/assign:self.stateindent[-1] {lead}
short text: append text after admonition label

## TextTranslator._depart_admonition#if:len(self.states[-1]) == 1 and self.states[-1][0][0] == 0 and MAXWIDTH - indent >= sum(len(s) for s in self.states[-1][0][1])/else/call:self.states[-1].insert {lead}
long text: append label before the block

## TextTranslator.visit_meta#raise:nodes.SkipNode {lead}
only valid for HTML
