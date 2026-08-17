---
style: plain
---

## <module> {doc}

    sphinx.writers.html
    ~~~~~~~~~~~~~~~~~~~

    docutils writers handling Sphinx' custom nodes.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.builders.html {lead}
For type annotation

## multiply_length {lead}
A good overview of the purpose behind these classes can be found here:
http://www.arnebrodowski.de/blog/write-your-own-restructuredtext-writer.html

## multiply_length {doc}
Multiply *length* (width or height) by *scale*.

## HTMLWriter.settings_spec {lead}
override embed-stylesheet default value to 0.

## HTMLWriter.translate#assign:visitor {lead}
sadly, this is mostly copied from parent class

## HTMLTranslator {doc}

    Our custom HTML translator.
    

## HTMLTranslator.docnames#item:self.builder.current_docname {trail}
for singlehtml builder

## HTMLTranslator.__init__#if:not isinstance(self.permalink_text, str) {lead}
support backwards-compatible setting to a bool

## HTMLTranslator.visit_start_of_file#call:self.docnames.append {lead}
only occurs in the single-file builder

## HTMLTranslator.visit_desc_signature#call:self.body.append {lead}
the id is set automatically

## HTMLTranslator.depart_desc_signature_line#if:node.get('add_permalink')/call:self.add_permalink_ref {lead}
the permalink info is on the parent desc_signature node

## HTMLTranslator.visit_desc_parameterlist#assign:self.required_params_left {lead}
How many required parameters are left.

## HTMLTranslator.visit_desc_parameter {lead}
If required parameters are still to come, then put the comma after
the parameter.  Otherwise, put the comma before.  This ensures that
signatures like the following render correctly (see issue #1001):

    foo([a, ]b, c[, d])


## HTMLTranslator.visit_reference {lead}
overwritten

## HTMLTranslator.visit_comment {lead}
overwritten -- we don't want source comments to show up in the HTML

## HTMLTranslator.visit_admonition {lead}
overwritten

## HTMLTranslator.get_secnumber#if:node.get('secnumber')/elif:isinstance(node.parent, nodes.section)/if:self.builder.name == 'singlehtml'/if:anchorname not in self.builder.secnumbers/assign:anchorname {trail}
try first heading which has no anchor

## HTMLTranslator.get_secnumber#if:node.get('secnumber')/elif:isinstance(node.parent, nodes.section)/if:self.builder.name == 'singlehtml'/else/if:anchorname not in self.builder.secnumbers/assign:anchorname {trail}
try first heading which has no anchor

## HTMLTranslator.generate_targets_for_listing {doc}
Generate hyperlink targets for listings.

        Original visit_bullet_list(), visit_definition_list() and visit_enumerated_list()
        generates hyperlink targets inside listing tags (<ul>, <ol> and <dl>) if multiple
        IDs are assigned to listings.  That is invalid DOM structure.
        (This is a bug of docutils <= 0.12)

        This exports hyperlink targets before listings to make valid DOM structure.
        

## HTMLTranslator.visit_bullet_list {lead}
overwritten

## HTMLTranslator.visit_bullet_list#if:len(node) == 1 and isinstance(node[0], addnodes.toctree)/raise:nodes.SkipNode {lead}
avoid emitting empty <ul></ul>

## HTMLTranslator.visit_enumerated_list {lead}
overwritten

## HTMLTranslator.visit_definition {lead}
overwritten

## HTMLTranslator.visit_definition#call:self.body.append {lead}
don't insert </dt> here.

## HTMLTranslator.depart_definition {lead}
overwritten

## HTMLTranslator.visit_classifier {lead}
overwritten

## HTMLTranslator.depart_classifier {lead}
overwritten

## HTMLTranslator.depart_classifier#if:not isinstance(next_node, nodes.classifier)/call:self.body.append {lead}
close `<dt>` tag at the tail of classifiers

## HTMLTranslator.visit_term {lead}
overwritten

## HTMLTranslator.depart_term {lead}
overwritten

## HTMLTranslator.depart_term#if:isinstance(next_node, nodes.classifier)/pass {lead}
Leave the end tag to `self.depart_classifier()`, in case
there's a classifier.

## HTMLTranslator.visit_title {lead}
overwritten

## HTMLTranslator.depart_title#if:self.permalink_text and self.builder.add_permalinks and node.parent.hasattr('ids') and node.parent['ids']/if:close_tag.startswith('</h') {lead}
add permalink anchor

## HTMLTranslator.visit_literal_block {lead}
overwritten

## HTMLTranslator.visit_literal_block#if:node.rawsource != node.astext()/return {lead}
most probably a parsed-literal block -- don't highlight

## HTMLTranslator.visit_literal_block#if:lang is self.builder.config.highlight_language/assign:opts {lead}
only pass highlighter options for original language

## HTMLTranslator.depart_caption#if:isinstance(node.parent, nodes.container) and node.parent.get('literal_block')~1 {lead}
append permalink if available

## HTMLTranslator.visit_block_quote {lead}
overwritten to add the <div> (for XHTML compliance)

## HTMLTranslator.visit_literal {lead}
overwritten

## HTMLTranslator.should_be_compact_paragraph {lead}
overwritten

## HTMLTranslator.should_be_compact_paragraph {doc}
Determine if the <p> tags around paragraph can be omitted.

## HTMLTranslator.should_be_compact_paragraph#if:isinstance(node.parent, addnodes.desc_content)/return {lead}
Never compact desc_content items.

## HTMLTranslator.should_be_compact_paragraph#if:isinstance(node.parent, addnodes.versionmodified)/return {lead}
Never compact versionmodified nodes.

## HTMLTranslator.visit_image {lead}
overwritten

## HTMLTranslator.visit_image#if:olduri in self.builder.images {lead}
rewrite the URI if the environment knows about it

## HTMLTranslator.visit_image#if:'scale' in node/if:not ('width' in node and 'height' in node) {lead}
Try to figure out image height and width.  Docutils does that too,
but it tries the final file name, which does not necessarily exist
yet at the time the HTML file is written.

## HTMLTranslator.depart_image {lead}
overwritten

## HTMLTranslator.visit_toctree#raise:nodes.SkipNode {lead}
this only happens when formatting a toc from env.tocs -- in this
case we don't want to include the subtree

## HTMLTranslator.visit_Text {lead}
overwritten

## HTMLTranslator.visit_Text#if:self.protect_literal_text/for:token in self.words_and_spaces.findall(encoded) {lead}
moved here from base class's visit_literal to support
more formatting in literal nodes

## HTMLTranslator.visit_Text#if:self.protect_literal_text/for:token in self.words_and_spaces.findall(encoded)/if:token.strip()/call:self.body.append {lead}
protect literal text from line wrapping

## HTMLTranslator.visit_Text#if:self.protect_literal_text/for:token in self.words_and_spaces.findall(encoded)/if:token.strip()/elif:token in ' \n'/call:self.body.append {lead}
allow breaks at whitespace

## HTMLTranslator.visit_Text#if:self.protect_literal_text/for:token in self.words_and_spaces.findall(encoded)/if:token.strip()/else/call:self.body.append {lead}
protect runs of multiple spaces; the last one can wrap

## HTMLTranslator.visit_table {lead}
overwritten to add even/odd classes
