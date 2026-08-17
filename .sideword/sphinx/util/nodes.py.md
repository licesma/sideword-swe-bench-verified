---
style: sphinx
---

## <module> {doc}
Docutils node-related utility functions for Sphinx.

## explicit_title_re {lead}
\x00 means the "<" was backslash-escaped

## caption_ref_re {trail}
b/w compat alias

## NodeMatcher {doc}
A helper class for Node.findall().

    It checks that the given node is an instance of the specified node-classes and
    has the specified node-attributes.

    For example, following example searches ``reference`` node having ``refdomain``
    and ``reftype`` attributes::

        matcher = NodeMatcher(nodes.reference, refdomain='std', reftype='citation')
        doctree.findall(matcher)
        # => [<reference ...>, <reference ...>, ...]

    A special value ``typing.Any`` matches any kind of node-attributes.  For example,
    following example searches ``reference`` node having ``refdomain`` attributes::

        from __future__ import annotations
from typing import Any
        matcher = NodeMatcher(nodes.reference, refdomain=Any)
        doctree.findall(matcher)
        # => [<reference ...>, <reference ...>, ...]
    

## NodeMatcher.match#try/except:Exception/return {lead}
for non-Element nodes

## get_full_module_name {doc}

    Return full module dotted path like: 'docutils.nodes.paragraph'

    :param nodes.Node node: target node
    :return: full module dotted path
    

## repr_domxml {doc}

    return DOM XML representation of the specified node like:
    '<paragraph translatable="False"><inline classes="versionmodified">New in version...'

    :param nodes.Node node: target node
    :param int length:
       length of return value to be striped. if false-value is specified, repr_domxml
       returns full of DOM XML representation.
    :return: DOM XML representation
    

## apply_source_workaround#if:isinstance(node, nodes.classifier) and not node.rawsource {lead}
workaround: nodes.term have wrong rawsource if classifier is specified.
The behavior of docutils-0.11, 0.12 is:
* when ``term text : classifier1 : classifier2`` is specified,
* rawsource of term node will have: ``term text : classifier1 : classifier2``
* rawsource of classifier node will be None

## apply_source_workaround#if:isinstance(node, nodes.classifier) and not node.rawsource/assign:node.rawsource {trail}
set 'classifier1' (or 'classifier2')

## apply_source_workaround#if:isinstance(node, nodes.classifier) and not node.rawsource/elif:isinstance(node, nodes.classifier) and not node.source/assign:node.source {lead}
docutils-0.15 fills in rawsource attribute, but not in source.

## apply_source_workaround#if:isinstance(node, nodes.term)/for:classifier in reversed(list(node.parent.findall(nodes.classifier))) {lead}
strip classifier from rawsource of term

## apply_source_workaround#if:isinstance(node, nodes.topic) and node.source is None/call:logger.debug {lead}
docutils-0.18 does not fill the source attribute of topic

## apply_source_workaround#if:isinstance(node, nodes.literal_block) and node.source is None {lead}
workaround: literal_block under bullet list (#4913)

## apply_source_workaround#if:not node.rawsource {lead}
workaround: recommonmark-0.2.0 doesn't set rawsource attribute

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, )) {lead~1}
workaround: some docutils nodes doesn't have source, line.

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, )) {lead~2}
\#1305 rubric directive

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, )) {lead~3}
\#1477 line node

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, )) {lead~4}
\#3093 image directive in substitution

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, )) {lead~5}
\#3335 field list syntax

## apply_source_workaround#if:isinstance(node, ( nodes.rubric, nodes.line, nodes.image, nodes.field_name, ))/assign:node.line {trail}
need fix docutils to get `node.line`

## IGNORED_NODES {lead}
XXX there are probably more

## is_translatable#if:isinstance(node, nodes.image) and (node.get('translatable') or node.get('alt')) {lead}
image node marked as translatable or having alt text

## is_translatable#if:isinstance(node, nodes.Inline) and 'translatable' not in node/return {lead}
inline node must not be translated if 'translatable' is not set

## is_translatable#if:isinstance(node, nodes.TextElement)/if:not node.source/return {trail}
built-in message

## is_translatable#if:isinstance(node, nodes.TextElement)/if:not node.get('translatable', True)/call:logger.debug {lead}
not(node['translatable'] == True or node['translatable'] is None)

## is_translatable#if:isinstance(node, nodes.TextElement)/if:isinstance(node, nodes.field_name) and node.children[0] == 'orphan' {lead}
<field_name>orphan</field_name>
XXX ignore all metadata (== docinfo)

## extract_messages {doc}
Extract translatable messages from a document tree.

## extract_messages#for:node in doctree.findall(is_translatable)/if:msg {lead}
XXX nodes rendering empty are likely a bug in sphinx.addnodes

## traverse_translatable_index {doc}
Traverse translatable index node from a document tree.

## nested_parse_with_titles {doc}
Version of state.nested_parse() that allows titles and does not require
    titles to have the same decoration as the calling document.

    This is useful when the parsed content comes from a completely different
    context, such as docstrings.
    

## nested_parse_with_titles#assign:surrounding_title_styles {lead}
hack around title style bookkeeping

## clean_astext {doc}
Like node.astext(), but ignore images.

## split_explicit_title {doc}
Split role content into title and target, if given.

## process_index_entry#for:index_type in pairindextypes/if:entry.startswith(f'{index_type}:')/call:logger.warning {lead}
xref RemovedInSphinx90Warning

## process_index_entry#for:index_type in pairindextypes/else/for:index_type in indextypes/else {lead}
shorthand notation for single entries

## inline_all_toctrees {doc}
Inline all toctrees in the *tree*.

    Record all docnames in *docnameset*, and output docnames with *colorfunc*.
    

## _make_id {doc}
Convert `string` into an identifier and return it.

    This function is a modified version of ``docutils.nodes.make_id()`` of
    docutils-0.16.

    Changes:

    * Allow to use capital alphabet characters
    * Allow to use dots (".") and underscores ("_") for an identifier
      without a leading character.

    # Author: David Goodger <goodger@python.org>
    # Maintainer: docutils-develop@lists.sourceforge.net
    # Copyright: This module has been placed in the public domain.
    

## _make_id#assign:id~3 {lead}
get rid of non-ascii characters.
'ascii' lowercase to prevent problems with turkish locale.

## _make_id#assign:id~4 {lead}
shrink runs of whitespace and replace by hyphen

## _non_id_translate#key:0x00f8 {trail}
o with stroke

## _non_id_translate#key:0x0111 {trail}
d with stroke

## _non_id_translate#key:0x0127 {trail}
h with stroke

## _non_id_translate#key:0x0131 {trail}
dotless i

## _non_id_translate#key:0x0142 {trail}
l with stroke

## _non_id_translate#key:0x0167 {trail}
t with stroke

## _non_id_translate#key:0x0180 {trail}
b with stroke

## _non_id_translate#key:0x0183 {trail}
b with topbar

## _non_id_translate#key:0x0188 {trail}
c with hook

## _non_id_translate#key:0x018c {trail}
d with topbar

## _non_id_translate#key:0x0192 {trail}
f with hook

## _non_id_translate#key:0x0199 {trail}
k with hook

## _non_id_translate#key:0x019a {trail}
l with bar

## _non_id_translate#key:0x019e {trail}
n with long right leg

## _non_id_translate#key:0x01a5 {trail}
p with hook

## _non_id_translate#key:0x01ab {trail}
t with palatal hook

## _non_id_translate#key:0x01ad {trail}
t with hook

## _non_id_translate#key:0x01b4 {trail}
y with hook

## _non_id_translate#key:0x01b6 {trail}
z with stroke

## _non_id_translate#key:0x01e5 {trail}
g with stroke

## _non_id_translate#key:0x0225 {trail}
z with hook

## _non_id_translate#key:0x0234 {trail}
l with curl

## _non_id_translate#key:0x0235 {trail}
n with curl

## _non_id_translate#key:0x0236 {trail}
t with curl

## _non_id_translate#key:0x0237 {trail}
dotless j

## _non_id_translate#key:0x023c {trail}
c with stroke

## _non_id_translate#key:0x023f {trail}
s with swash tail

## _non_id_translate#key:0x0240 {trail}
z with swash tail

## _non_id_translate#key:0x0247 {trail}
e with stroke

## _non_id_translate#key:0x0249 {trail}
j with stroke

## _non_id_translate#key:0x024b {trail}
q with hook tail

## _non_id_translate#key:0x024d {trail}
r with stroke

## _non_id_translate#key:0x024f {trail}
y with stroke

## _non_id_translate_digraphs#key:0x00df {trail}
ligature sz

## _non_id_translate_digraphs#key:0x00e6 {trail}
ae

## _non_id_translate_digraphs#key:0x0153 {trail}
ligature oe

## _non_id_translate_digraphs#key:0x0238 {trail}
db digraph

## _non_id_translate_digraphs#key:0x0239 {trail}
qp digraph

## make_id {doc}
Generate an appropriate node_id for given *prefix* and *term*.

## make_id#if:prefix and term {lead}
try to generate node_id by *term*

## make_id#if:prefix and term/if:node_id == prefix/assign:node_id {lead}
*term* is not good to generate a node_id.

## make_id#if:prefix and term/elif:term/if:node_id == ''/assign:node_id {trail}
fallback to None

## find_pending_xref_condition {doc}
Pick matched pending_xref_condition node up from the pending_xref.

## make_refnode {doc}
Shortcut to create a reference node.

## is_smartquotable {doc}
Check whether the node is smart-quotable or not.

## process_only_nodes {doc}
Filter ``only`` nodes which do not match *tags*.

## process_only_nodes#for:node in document.findall(addnodes.only)/try/else/if:ret/else/call:node.replace_self {lead}
A comment on the comment() nodes being inserted: replacing by [] would
result in a "Losing ids" exception if there is a target node before
the only node, so we make sure docutils can transfer the id to
something, even if it's just a comment and will lose the id anyway...

## _copy_except__document {doc}
Monkey-patch ```nodes.Element.copy``` to not copy the ``_document``
    attribute.

    xref: https://github.com/sphinx-doc/sphinx/issues/11116#issuecomment-1376767086
    
