---
style: sphinx
---

## <module> {doc}
Document tree nodes that Sphinx defines on top of those in Docutils.

## _DEPRECATED_OBJECTS {lead}
deprecated name -> (object to return, canonical path or empty string)

## document {doc}
The document root element patched by Sphinx.

    This fixes that document.set_id() does not support a node having multiple node Ids.
    see https://sourceforge.net/p/docutils/patches/167/

    .. important:: This is only for Sphinx internal use.  Please don't use this
                   in your extensions.  It will be removed without deprecation period.
    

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

## _desc_classes_injector {lead}
\############################################################
Domain-specific object descriptions (class, function etc.)
\############################################################

## _desc_classes_injector {doc}
Helper base class for injecting a fixed list of classes.

    Use as the first base class.
    

## desc {lead}
Top-level nodes
\################

## desc {doc}
Node for a list of object signatures and a common description of them.

    Contains one or more :py:class:`desc_signature` nodes
    and then a single :py:class:`desc_content` node.

    This node always has two classes:

    - The name of the domain it belongs to, e.g., ``py`` or ``cpp``.
    - The name of the object type in the domain, e.g., ``function``.
    

## desc {post}
TODO: can we introduce a constructor
 that forces the specification of the domain and objtyp?

## desc_signature {doc}
Node for a single object signature.

    As default the signature is a single-line signature.
    Set ``is_multiline = True`` to describe a multi-line signature.
    In that case all child nodes must be :py:class:`desc_signature_line` nodes.

    This node always has the classes ``sig``, ``sig-object``, and the domain it belongs to.
    

## desc_signature.classes {lead}
Note: the domain name is being added through a post-transform DescSigAddDomainAsClass

## desc_signature_line {doc}
Node for a line in a multi-line object signature.

    It should only be used as a child of a :py:class:`desc_signature`
    with ``is_multiline`` set to ``True``.
    Set ``add_permalink = True`` for the line that should get the permalink.
    

## desc_content {doc}
Node for object description content.

    Must be the last child node in a :py:class:`desc` node.
    

## desc_inline {doc}
Node for a signature fragment in inline text.

    This is for example used for roles like :rst:role:`cpp:expr`.

    This node always has the classes ``sig``, ``sig-inline``,
    and the name of the domain it belongs to.
    

## desc_name {lead~1}
Nodes for high-level structure in signatures
\#############################################

## desc_name {lead~2}
nodes to use within a desc_signature or desc_signature_line

## desc_name {doc}
Node for the main object name.

    For example, in the declaration of a Python class ``MyModule.MyClass``,
    the main name is ``MyClass``.

    This node always has the class ``sig-name``.
    

## desc_name.classes#item:'sig-name' {trail}
'descname' is for backwards compatibility

## desc_addname {doc}
Node for additional name parts for an object.

    For example, in the declaration of a Python class ``MyModule.MyClass``,
    the additional name part is ``MyModule.``.

    This node always has the class ``sig-prename``.
    

## desc_addname.classes {lead}
'descclassname' is for backwards compatibility

## desc_classname {lead}
compatibility alias

## desc_type {doc}
Node for return types or object type names.

## desc_returns {doc}
Node for a "returns" annotation (a la -> in Python).

## desc_parameterlist {doc}
Node for a general parameter list.

    As default the parameter list is written in line with the rest of the signature.
    Set ``multi_line_parameter_list = True`` to describe a multi-line parameter list.
    In that case each parameter will then be written on its own, indented line.
    

## desc_parameter {doc}
Node for a single parameter.

## desc_optional {doc}
Node for marking optional parts of the parameter list.

## desc_annotation {doc}
Node for signature annotations (not Python 3-style annotations).

## desc_sig_element {lead~1}
Leaf nodes for markup of text fragments
\########################################

## desc_sig_element {lead~2}
Signature text elements, generally translated to node.inline
in SigElementFallbackTransform.
When adding a new one, add it to SIG_ELEMENTS.

## desc_sig_element {doc}
Common parent class of nodes for inline text of a signature.

## desc_sig_space {lead}
to not reinvent the wheel, the classes in the following desc_sig classes
are based on those used in Pygments

## desc_sig_space {doc}
Node for a space in a signature.

## desc_sig_name {doc}
Node for an identifier in a signature.

## desc_sig_operator {doc}
Node for an operator in a signature.

## desc_sig_punctuation {doc}
Node for punctuation in a signature.

## desc_sig_keyword {doc}
Node for a general keyword in a signature.

## desc_sig_keyword_type {doc}
Node for a keyword which is a built-in type in a signature.

## desc_sig_literal_number {doc}
Node for a numeric literal in a signature.

## desc_sig_literal_string {doc}
Node for a string literal in a signature.

## desc_sig_literal_char {doc}
Node for a character literal in a signature.

## versionmodified {lead}
\##############################################################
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
This node is deprecated.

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

## pending_xref {lead}
inline nodes

## pending_xref {doc}
Node for cross-references that cannot be resolved without complete
    information about all documents.

    These nodes are resolved before writing output, in
    BuildEnvironment.resolve_references.
    

## pending_xref_condition {doc}
Node representing a potential way to create a cross-reference and the
    condition in which this way should be used.

    This node is only allowed to be placed under a :py:class:`pending_xref`
    node.  A **pending_xref** node must contain either no **pending_xref_condition**
    nodes or it must only contains **pending_xref_condition** nodes.

    The cross-reference resolver will replace a :py:class:`pending_xref` which
    contains **pending_xref_condition** nodes by the content of exactly one of
    those **pending_xref_condition** nodes' content. It uses the **condition**
    attribute to decide which **pending_xref_condition** node's content to
    use. For example, let us consider how the cross-reference resolver acts on::

        <pending_xref refdomain="py" reftarget="io.StringIO ...>
            <pending_xref_condition condition="resolved">
                <literal>
                    StringIO
            <pending_xref_condition condition="*">
                <literal>
                    io.StringIO

    If the cross-reference resolver successfully resolves the cross-reference,
    then it rewrites the **pending_xref** as::

        <reference>
            <literal>
                StringIO

    Otherwise, if the cross-reference resolution failed, it rewrites the
    **pending_xref** as::

        <reference>
            <literal>
                io.StringIO

    The **pending_xref_condition** node should have **condition** attribute.
    Domains can be store their individual conditions into the attribute to
    filter contents on resolving phase.  As a reserved condition name,
    ``condition="*"`` is used for the fallback of resolution failure.
    Additionally, as a recommended condition name, ``condition="resolved"``
    represents a resolution success in the intersphinx module.

    .. versionadded:: 4.0
    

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
    

## manpage {doc}
Node for references to manpages.
