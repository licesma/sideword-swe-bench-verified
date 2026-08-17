---
style: plain
---

## <module> {doc}
Custom docutils writer for LaTeX.

Much of this code is adapted from Dave Kuhlman's "docpy" writer from his
docutils sandbox.


## <module>#try/except:ImportError/import:roman {lead}
In Debian/Ubuntu, roman package is provided as roman, not as docutils.utils.roman

## collected_footnote {doc}
Footnotes that are collected are assigned this class.

## Table {lead}
Helper classes

## Table {doc}
A table data

## Table.col {lead}
current position

## Table.cells {lead}
A dict mapping a table location to a cell_id (cell = rectangular area)

## Table.cell_id {trail}
last assigned cell_id

## Table.is_longtable {doc}
True if and only if table uses longtable environment.

## Table.get_table_type {doc}
Returns the LaTeX environment name for the table.

        The class currently supports:

        * longtable
        * tabular
        * tabulary
        

## Table.get_colspec {doc}
Returns a column spec of table.

        This is what LaTeX calls the 'preamble argument' of the used table environment.

        .. note::

           The ``\\X`` and ``T`` column type specifiers are defined in
           ``sphinxlatextables.sty``.
        

## Table.get_colspec#if:self.colwidths and 'colwidths-given' in self.classes/elif:self.get_table_type() == 'tabulary'/return {lead}
sphinx.sty sets T to be J by default.

## Table.add_cell {doc}
Adds a new cell to a table.

        It will be located at current position: (``self.row``, ``self.col``).
        

## Table.cell {doc}
Returns a cell object (i.e. rectangular area) containing given position.

        If no option arguments: ``row`` or ``col`` are given, the current position;
        ``self.row`` and ``self.col`` are used to get a cell object by default.
        

## TableCell {doc}
Data of a cell in a table.

## TableCell.__init__#while:table.cells[(self.row - 1, self.col)] == self.cell_id {lead}
adjust position for multirow/multicol cell

## TableCell.width {doc}
Returns the cell width.

## TableCell.height {doc}
Returns the cell height.

## escape_abbr {doc}
Adjust spacing after abbreviations.

## rstdim_to_latexdim {doc}
Convert `width_str` with rst length to LaTeX length.

## rstdim_to_latexdim#if:scale == 100/call:float/arg:amount {trail}
validate amount is float

## rstdim_to_latexdim#if:scale == 100/if:unit in ('', "px")/elif:unit == 'pt'/assign:res {trail}
convert to 'bp'

## LaTeXTranslator.secnumdepth {trail}
legacy sphinxhowto.cls uses this, whereas article.cls

## LaTeXTranslator.ignore_missing_images {lead}
default is originally 3. For book/report, 2 is already LaTeX default.

## LaTeXTranslator.in_title {lead}
flags

## LaTeXTranslator.elements {lead}
sort out some elements

## LaTeXTranslator.sectionnames {lead}
initial section names

## LaTeXTranslator.top_sectionlevel {lead}
determine top section level

## LaTeXTranslator.__init__#if:self.config.numfig/if:self.numfig_secnum_depth > 0 {trail}
default is 1

## LaTeXTranslator.__init__#if:self.config.numfig/if:self.numfig_secnum_depth > 0/if:len(self.sectionnames) < len(LATEXSECTIONNAMES) and self.top_sectionlevel > 0 {lead}
numfig_secnum_depth as passed to sphinx.sty indices same names as in
LATEXSECTIONNAMES but with -1 for part, 0 for chapter, 1 for section...

## LaTeXTranslator.__init__#if:self.config.numfig/if:self.numfig_secnum_depth > 0/assign:self.numfig_secnum_depth {lead}
this (minus one) will serve as minimum to LaTeX's secnumdepth

## LaTeXTranslator.__init__#if:self.config.numfig/if:self.numfig_secnum_depth > 0/call:sphinxpkgoptions.append {lead}
if passed key value is < 1 LaTeX will act as if 0; see sphinx.sty

## LaTeXTranslator.__init__#if:self.config.language not in {'en', 'ja'} and 'fncychap' not in self.config.latex_elements/assign:self.elements['fncychap'] {lead}
use Sonny style if any language specified (except English)

## LaTeXTranslator.__init__#if:not self.babel.is_supported_language()/call:logger.warning {lead}
emit warning if specified language is invalid
(only emitting, nothing changed to processing)

## LaTeXTranslator.__init__#assign:minsecnumdepth {trail}
2 from legacy sphinx manual/howto

## LaTeXTranslator.__init__#if:self.document.get('tocdepth')/assign:tocdepth {lead}
reduce tocdepth if `part` or `chapter` is used for top_sectionlevel
  tocdepth = -1: show only parts
  tocdepth =  0: show parts and chapters
  tocdepth =  1: show parts, chapters and sections
  tocdepth =  2: show parts, chapters, sections and subsections
  ...

## LaTeXTranslator.__init__#if:self.document.get('tocdepth')/if:len(self.sectionnames) < len(LATEXSECTIONNAMES) and self.top_sectionlevel > 0/assign:tocdepth {trail}
because top_sectionlevel is shifted by -1

## LaTeXTranslator.__init__#if:self.document.get('tocdepth')/if:tocdepth > len(LATEXSECTIONNAMES) - 2 {trail}
default is 5 <-> subparagraph

## LaTeXTranslator.babel_renewcommand#if:self.elements['multilingual']/else {trail}
babel is disabled (mainly for Japanese environment)

## LaTeXTranslator.generate_indices.generate#for:i, (letter, entries) in enumerate(content)/for:entry in entries/if:entry[4]/call:ret.append {lead}
add "extra" info

## LaTeXTranslator.generate_indices#assign:indices_config {lead}
latex_domain_indices can be False/True or a list of index names

## LaTeXTranslator.table {doc}
Get current table.

## LaTeXTranslator.visit_document#if:self.first_document == 1/assign:self.first_document {lead}
the first document is all the regular content ...

## LaTeXTranslator.visit_document#if:self.first_document == 1/elif:self.first_document == 0/call:self.body.append {lead}
... and all others are the appendices

## LaTeXTranslator.sectionlevel {lead}
"- 1" because the level is increased before the title is visited

## LaTeXTranslator.visit_title#if:isinstance(parent, addnodes.seealso)/raise:nodes.SkipNode {lead}
the environment already handles this

## LaTeXTranslator.visit_title#if:isinstance(parent, nodes.section)/if:self.this_is_the_title/if:not self.elements['title']/assign:self.elements['title'] {lead}
text needs to be escaped since it is inserted into
the output literally

## LaTeXTranslator.visit_title#if:isinstance(parent, nodes.section)/try/except:IndexError/call:self.body.append {lead}
just use "subparagraph", it's not numbered anyway

## LaTeXTranslator.visit_title#if:isinstance(parent, nodes.section)/elif:isinstance(parent, nodes.table)/call:self.pushbody {lead}
Redirect body output until title is finished.

## LaTeXTranslator.visit_desc {lead~1}
\############################################################
Domain-specific object descriptions
\############################################################

## LaTeXTranslator.visit_desc {lead~2}
Top-level nodes for descriptions
\#################################

## LaTeXTranslator.visit_desc_name {lead}
Nodes for high-level structure in signatures
\#############################################

## LaTeXTranslator.visit_desc_parameterlist#call:self.body.append {lead}
close name, open parameterlist

## LaTeXTranslator.list_is_required_param {lead}
Counts as what we call a parameter group either a required parameter, or a
set of contiguous optional ones.

## LaTeXTranslator.required_params_left {lead}
How many required parameters are left.

## LaTeXTranslator.depart_desc_parameterlist#call:self.body.append {lead}
close parameterlist, open return annotation

## LaTeXTranslator.depart_desc_optional#if:self.multi_line_parameter_list/if:self.optional_param_level == self.max_optional_param_level - 1 {lead}
If it's the first time we go down one level, add the separator before the
bracket.

## LaTeXTranslator.visit_seealso {lead}
\#############################################

## LaTeXTranslator.visit_footnote#if:'referred' in node/pass {lead}
TODO: in future maybe output a latex macro with backrefs here

## LaTeXTranslator.visit_table#if:len(self.tables) == 1/assign:self.table.has_problematic {lead}
change type of parent table to tabular
see https://groups.google.com/d/msg/sphinx-users/7m3NeOBixeo/9LKP2B4WBQAJ

## LaTeXTranslator.visit_thead#call:self.pushbody {lead}
Redirect head output until header is finished.

## LaTeXTranslator.visit_tbody#call:self.pushbody {lead}
Redirect body output until table is finished.

## LaTeXTranslator.visit_row#while:True {lead}
fill columns if the row starts with the bottom of multirow cell

## LaTeXTranslator.visit_row#while:True/if:cell is None {trail}
not a bottom of multirow cell

## LaTeXTranslator.visit_row#while:True/assign:self.table.col {lead}
a bottom of multirow cell

## LaTeXTranslator.visit_row#while:True/if:cell.width == 1/call:self.body.append {lead}
insert suitable strut for equalizing row heights in given multirow

## LaTeXTranslator.visit_row#while:True/if:cell.width == 1/else {trail}
use \multicolumn for wide multirow cell

## LaTeXTranslator.depart_row#if:all(underlined)/else/call:underlined.extend/arg:[False]/item:False {trail}
sentinel

## LaTeXTranslator.depart_row#if:all(underlined)/else/while:i < self.table.colcount/assign:j {lead}
each time here underlined[i] is True

## LaTeXTranslator.visit_entry#if:cell.height > 1/call:self.body.append {lead}
\sphinxmultirow 2nd arg "cell_id" will serve as id for LaTeX macros as well

## LaTeXTranslator.depart_entry#if:self.needs_linetrimming/while:body and body[0] == CR {lead}
Remove empty lines from top of merged cell

## LaTeXTranslator.depart_entry#while:True {lead}
fill columns if next ones are a bottom of wide-multirow cell

## LaTeXTranslator.depart_entry#while:True/if:nextcell is None {trail}
not a bottom of multirow cell

## LaTeXTranslator.depart_entry#while:True/call:self.body.append {lead}
a bottom part of multirow cell

## LaTeXTranslator.depart_entry#while:True/if:nextcell.width == 1/call:self.body.append {lead}
insert suitable strut for equalizing row heights in multirow
they also serve to clear colour panels which would hide the text

## LaTeXTranslator.depart_entry#while:True/if:nextcell.width == 1/else/call:self.body.append {lead}
use \multicolumn for not first row of wide multirow cell

## LaTeXTranslator.visit_acks#assign:bullet_list {lead}
this is a list in the source, but should be rendered as a
comma-separated list here

## LaTeXTranslator.visit_enumerated_list.get_enumtype#if:'alpha' in enumtype and (node.get('start', 0) + len(node)) > 26/assign:enumtype {lead}
fallback to arabic if alphabet counter overflows

## LaTeXTranslator.visit_list_item#call:self.body.append {lead}
Append "{}" in case the next character is "[", which would break
LaTeX's list environment (no numbering and the "[" is not printed).

## LaTeXTranslator.visit_paragraph#if:index > 0 and isinstance(node.parent, nodes.compound) and not isinstance(node.parent[index - 1], nodes.paragraph) and not isinstance(node.parent[index - 1], nodes.compound)/call:self.body.append {lead}
insert blank line, if the paragraph follows a non-paragraph node in a compound

## LaTeXTranslator.visit_paragraph#if:index > 0 and isinstance(node.parent, nodes.compound) and not isinstance(node.parent[index - 1], nodes.paragraph) and not isinstance(node.parent[index - 1], nodes.compound)/elif:index == 1 and isinstance(node.parent, (nodes.footnote, footnotetext))/pass {lead}
don't insert blank line, if the paragraph is second child of a footnote
(first one is label node)

## LaTeXTranslator.visit_paragraph#if:index > 0 and isinstance(node.parent, nodes.compound) and not isinstance(node.parent[index - 1], nodes.paragraph) and not isinstance(node.parent[index - 1], nodes.compound)/else/call:self.body.extend {lead}
the \sphinxAtStartPar is to allow hyphenation of first word of
a paragraph in narrow contexts such as in a table cell
added as two items (cf. line trimming in depart_entry())

## LaTeXTranslator.depart_hlistcol#pass {lead}
\columnbreak would guarantee same columns as in html output.  But
some testing with long items showed that columns may be too uneven.
And in case only of short items, the automatic column breaks should
match the ones pre-computed by the hlist() directive.
self.body.append(r'\columnbreak\n')

## LaTeXTranslator.is_inline {doc}
Check whether a node represents an inline element.

## LaTeXTranslator.visit_image#assign:pre {trail}
in reverse order

## LaTeXTranslator.visit_image#if:'scale' in node/if:not include_graphics_options/call:include_graphics_options.append {lead}
if no "width" nor "height", \sphinxincludegraphics will fit
to the available text width if oversized after rescaling.

## LaTeXTranslator.visit_image#if:'align' in node/assign:align_prepost/key:(1, 'top') {lead}
By default latex aligns the top of an image.

## LaTeXTranslator.visit_image#if:'align' in node/assign:align_prepost/key:(0, 'left') {lead}
These 2 don't exactly do the right thing.  The image should
be floated alongside the paragraph.  See
https://www.w3.org/TR/html4/struct/objects.html#adef-align-IMG

## LaTeXTranslator.visit_image#if:node['uri'] in self.builder.images/else/if:self.ignore_missing_images {lead}
missing image!

## LaTeXTranslator.visit_image#if:uri.find('://') != -1/return {lead}
ignore remote images

## LaTeXTranslator.visit_image#if:self.in_title and base/assign:cmd {lead}
Lowercase tokens forcely because some fncychap themes capitalize
the options of \sphinxincludegraphics unexpectedly (ex. WIDTH=...).

## LaTeXTranslator.visit_image#if:'#' in base {lead}
escape filepath for includegraphics, https://tex.stackexchange.com/a/202714/41112

## LaTeXTranslator.visit_figure#if:self.table/if:'width' in node {lead}
TODO: support align option

## LaTeXTranslator.visit_figure#if:self.table/elif:node.get('align', '') in ('left', 'right')/call:self.body.append~1/arg:BLANKLINE {trail}
Insert a blank line to prevent infinite loop

## LaTeXTranslator.visit_figure#if:self.table/elif:node.get('align', '') in ('left', 'right')/call:self.body.append~1/arg:BLANKLINE {post}
https://github.com/sphinx-doc/sphinx/issues/7059

## LaTeXTranslator.visit_figure#if:self.table/elif:node.get('align', '') in ('left', 'right')/call:self.context.append/arg:r'\end{wrapfigure}' + BLANKLINE + r'\mbox{}\par\vskip-\dimexpr\baselineskip+\parskip\relax' + CR {trail}
avoid disappearance if no text next issues/11079

## LaTeXTranslator.visit_target.add_target#if:id.startswith('index-') {lead}
indexing uses standard LaTeX index markup, so the targets
will be generated differently

## LaTeXTranslator.visit_target.add_target#if:id.startswith('equation-') {lead}
equations also need no extra blank line nor hypertarget
TODO: fix this dependency on mathbase extension internals

## LaTeXTranslator.visit_target.add_target#assign:index {lead}
insert blank line, if the target follows a paragraph node

## LaTeXTranslator.visit_target.add_target#assign:anchor {lead}
do not generate \phantomsection in \section{}

## LaTeXTranslator.visit_target#assign:next_node {lead}
skip if visitor for next node supports hyperlink

## LaTeXTranslator.visit_target#if:node.get('refid')/if:isinstance(prev_node, nodes.reference) and node['refid'] == prev_node['refid']/pass {lead}
a target for a hyperlink reference having alias

## LaTeXTranslator.visit_target#if:node.get('ismod', False) {lead}
Temporary fix for https://github.com/sphinx-doc/sphinx/issues/11093
TODO: investigate if a more elegant solution exists (see comments of #11093)

## LaTeXTranslator.visit_target.has_dup_label {lead}
Detect if the previous nodes are label targets. If so, remove
the refid thereof from node['ids'] to avoid duplicated ids.

## LaTeXTranslator.visit_target#if:node.get('ismod', False)/if:has_dup_label(prev)/assign:ids {trail}
copy to avoid side-effects

## LaTeXTranslator.visit_target#if:node.get('ismod', False)/if:has_dup_label(prev)/else/assign:ids/arg:node['ids'] {trail}
read-only iterator

## LaTeXTranslator.visit_target#if:node.get('ismod', False)/else/assign:ids/arg:node['ids'] {trail}
read-only iterator

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('#')/assign:id {lead}
references to labels in the same document

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('%')/assign:hashindex {lead}
references to documents or labels inside documents

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('%')/if:hashindex == -1/assign:id {lead}
reference to the document

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('%')/if:hashindex == -1/else/assign:id {lead}
reference to a label

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('%')/if:len(node) and isinstance(node[0], nodes.Element) and 'std-term' in node[0].get('classes', [])/call:self.context.append {lead}
don't add a pageref for glossary terms

## LaTeXTranslator.visit_reference#if:self.in_title or not uri/elif:uri.startswith('%')/if:len(node) and isinstance(node[0], nodes.Element) and 'std-term' in node[0].get('classes', [])/call:self.body.append {lead}
mark up as termreference

## LaTeXTranslator.visit_number_reference#if:r'\{name\}' in title or r'\{number\}' in title/assign:title {lead}
new style format (cf. "Fig.%{number}")

## LaTeXTranslator.visit_number_reference#if:r'\{name\}' in title or r'\{number\}' in title/else/assign:text {lead}
old style format (cf. "Fig.%{number}")

## LaTeXTranslator.visit_abbreviation#if:node.hasattr('explanation') and abbr not in self.handled_abbrs {lead}
spell out the explanation once

## LaTeXTranslator.visit_thebibliography#if:len(longest_label) > MAX_CITATION_LABEL_LENGTH/assign:longest_label {lead}
adjust max width of citation labels not to break the layout

## LaTeXTranslator.depart_footnotetext#call:self.body.append~1 {lead}
the \ignorespaces in particular for after table header use

## LaTeXTranslator.visit_literal_block#if:node.rawsource != node.astext()/assign:self.in_parsed_literal {lead}
most probably a parsed-literal block -- don't highlight

## LaTeXTranslator.visit_literal_block#if:node.rawsource != node.astext()/else/if:self.in_footnote/elif:self.table {lead}
if in table raise verbatim flag to avoid "tabulary" environment
and opt for sphinxVerbatimintable to handle caption & long lines

## LaTeXTranslator.visit_literal_block#if:node.rawsource != node.astext()/else/assign:hlcode~2 {lead}
get consistent trailer

## LaTeXTranslator.visit_literal_block#if:node.rawsource != node.astext()/else/assign:hlcode~2 {trail}
strip \end{Verbatim}

## LaTeXTranslator.visit_block_quote#assign:done {lead}
If the block quote contains a single object and that object
is a list, then generate a list not a block quote.
This lets us indent lists.

## LaTeXTranslator.visit_option {lead}
option node handling copied from docutils' latex writer

## LaTeXTranslator.visit_option#if:self.context[-1]/call:self.body.append {lead}
this is not the first option

## LaTeXTranslator.depart_option#assign:self.context[-1] {lead}
flag that the first option is done.

## LaTeXTranslator.visit_option_argument {doc}
The delimiter between an option and its argument.

## LaTeXTranslator.visit_option_group#call:self.context.append {lead}
flag for first option

## LaTeXTranslator.depart_option_group#call:self.context.pop {trail}
the flag

## LaTeXTranslator.visit_header {lead}
docutils-generated elements that we don't support

## LaTeXTranslator.encode {lead}
text handling

## LaTeXTranslator.encode#if:self.literal_whitespace/assign:text {lead}
Insert a blank before the newline, to avoid
! LaTeX Error: There's no line here to end.

## LaTeXTranslator.encode_uri#return {lead}
TODO: it is probably wrong that this uses texescape.escape()
      this must be checked against hyperref package exact dealings
      mainly, %, #, {, } and \ need escaping via a \ escape
in \href, the tilde is allowed and must be represented literally

## LaTeXTranslator.visit_meta#raise:nodes.SkipNode {lead}
only valid for HTML

## <module>#import:sphinx.builders.latex.nodes {lead}
FIXME: Workaround to avoid circular import
refs: https://github.com/sphinx-doc/sphinx/issues/5433
