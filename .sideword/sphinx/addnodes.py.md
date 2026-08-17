---
style: sphinx
---

## <module> {doc}

    sphinx.addnodes
    ~~~~~~~~~~~~~~~

    Additional docutils nodes.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## document {doc}
The document root element patched by Sphinx.

    This fixes that document.set_id() does not support a node having multiple node Ids.
    see https://sourceforge.net/p/docutils/patches/167/

    .. important:: This is only for Sphinx internal use.  Please don't use this
                   in your extensions.  It will be removed without deprecation period.
    

## document.set_id#if:docutils.__version_info__ < (0, 17)/for:node_id in node['ids'] {lead}
register other node IDs forcedly

## translatable {doc}
Node which supports translation.

    The translation goes forward with following steps:

    1. Preserve original translatable messages
    2. Apply translated messages from message catalog
    3. Extract preserved messages (for gettext builder)

    The translatable nodes MUST preserve original messages.
    And these messages should not be overridden at applying step.
    Because they are used at final step; extraction.
    

## translatable.preserve_original_messages {doc}
Preserve original translatable messages.

## translatable.apply_translated_message {doc}
Apply translated message.

## translatable.extract_original_messages {doc}
Extract translation messages.

        :returns: list of extracted messages or messages generator
        

## not_smartquotable {doc}
A node which does not support smart-quotes.

## toctree {doc}
Node for inserting a "TOC tree".

## toctree.preserve_original_messages#assign:rawentries {lead}
toctree entries

## toctree.preserve_original_messages#if:self.get('caption') {lead}
:caption: option

## toctree.apply_translated_message#for:i, (title, docname) in enumerate(self['entries']) {lead}
toctree entries

## toctree.apply_translated_message#if:self.get('rawcaption') == original_message {lead}
:caption: option

## toctree.extract_original_messages#call:messages.extend {lead}
toctree entries

## toctree.extract_original_messages#if:'rawcaption' in self {lead}
:caption: option

## desc {lead}
domain-specific object descriptions (class, function etc.)

## desc {doc}
Node for object descriptions.

    This node is similar to a "definition list" with one definition.  It
    contains one or more ``desc_signature`` and a ``desc_content``.
    

## desc_signature {doc}
Node for object signatures.

    The "term" part of the custom Sphinx definition list.

    As default the signature is a single line signature,
    but set ``is_multiline = True`` to describe a multi-line signature.
    In that case all child nodes must be ``desc_signature_line`` nodes.
    

## desc_signature_line {doc}
Node for a line in a multi-line object signatures.

    It should only be used in a ``desc_signature`` with ``is_multiline`` set.
    Set ``add_permalink = True`` for the line that should get the permalink.
    

## desc_addname {lead}
nodes to use within a desc_signature or desc_signature_line

## desc_addname {doc}
Node for additional name parts (module name, class name).

## desc_classname {lead}
compatibility alias

## desc_type {doc}
Node for return types or object type names.

## desc_returns {doc}
Node for a "returns" annotation (a la -> in Python).

## desc_name {doc}
Node for the main object name.

## desc_parameterlist {doc}
Node for a general parameter list.

## desc_parameter {doc}
Node for a single parameter.

## desc_optional {doc}
Node for marking optional parts of the parameter list.

## desc_annotation {doc}
Node for signature annotations (not Python 3-style annotations).

## desc_content {doc}
Node for object description content.

    This is the "definition" part of the custom Sphinx definition list.
    

## desc_sig_element {doc}
Common parent class of nodes for inline text of a signature.

## desc_sig_name {doc}
Node for a name in a signature.

## desc_sig_operator {doc}
Node for an operator in a signature.

## desc_sig_punctuation {doc}
Node for a punctuation in a signature.

## versionmodified {lead}
new admonition-like constructs

## versionmodified {doc}
Node for version change entries.

    Currently used for "versionadded", "versionchanged" and "deprecated"
    directives.
    

## seealso {doc}
Custom "see also" admonition.

## productionlist {doc}
Node for grammar production lists.

    Contains ``production`` nodes.
    

## production {doc}
Node for a single grammar production rule.

## index {lead}
other directive-level nodes

## index {doc}
Node for index entries.

    This node is created by the ``index`` directive and has one attribute,
    ``entries``.  Its value is a list of 5-tuples of ``(entrytype, entryname,
    target, ignored, key)``.

    *entrytype* is one of "single", "pair", "double", "triple".

    *key* is categorization characters (usually a single character) for
    general index page. For the details of this, please see also:
    :rst:dir:`glossary` and issue #2320.
    

## centered {doc}
Deprecated.

## acks {doc}
Special node for "acks" lists.

## hlist {doc}
Node for "horizontal lists", i.e. lists that should be compressed to
    take up less vertical space.
    

## hlistcol {doc}
Node for one column in a horizontal list.

## compact_paragraph {doc}
Node for a compact paragraph (which never makes a <p> node).

## glossary {doc}
Node to insert a glossary.

## only {doc}
Node for "only" directives (conditional inclusion based on tags).

## start_of_file {lead}
meta-information nodes

## start_of_file {doc}
Node to mark start of a new file, used in the LaTeX builder only.

## highlightlang {doc}
Inserted to set the highlight language and line number options for
    subsequent code blocks.
    

## tabular_col_spec {doc}
Node for specifying tabular columns, used for LaTeX output.

## meta {doc}
Node for meta directive -- same as docutils' standard meta node,
    but pickleable.
    

## pending_xref {lead}
inline nodes

## pending_xref {doc}
Node for cross-references that cannot be resolved without complete
    information about all documents.

    These nodes are resolved before writing output, in
    BuildEnvironment.resolve_references.
    

## number_reference {doc}
Node for number references, similar to pending_xref.

## download_reference {doc}
Node for download references, similar to pending_xref.

## literal_emphasis {doc}
Node that behaves like `emphasis`, but further text processors are not
    applied (e.g. smartypants for HTML output).
    

## literal_strong {doc}
Node that behaves like `strong`, but further text processors are not
    applied (e.g. smartypants for HTML output).
    

## abbreviation {doc}
Node for abbreviations with explanations.

    .. deprecated:: 2.0
    

## manpage {doc}
Node for references to manpages.
