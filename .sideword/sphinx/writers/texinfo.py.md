---
style: plain
---

## <module> {doc}

    sphinx.writers.texinfo
    ~~~~~~~~~~~~~~~~~~~~~~

    Custom docutils writer for Texinfo.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.builders.texinfo {lead}
For type annotation

## find_subsections {doc}
Return a list of subsections for the given ``section``.

## smart_capwords {doc}
Like string.capwords() but does not capitalize words that already
    contain a capital letter.

## TexinfoWriter {doc}
Texinfo writer for generating Texinfo documents.

## TexinfoTranslator.written_ids {post}
node names and anchors in output

## TexinfoTranslator.referenced_ids {lead}
node names and anchors that should be in output

## TexinfoTranslator.indices {post}
(node name, content)

## TexinfoTranslator.short_ids {post}
anchors --> short ids

## TexinfoTranslator.node_names {post}
node name --> node's name to display

## TexinfoTranslator.node_menus {post}
node name --> node's menu entries

## TexinfoTranslator.rellinks {post}
node name --> (next, previous, up)

## TexinfoTranslator.finish#while:self.referenced_ids/assign:r {lead}
handle xrefs with missing anchors

## TexinfoTranslator.init_settings {lead}
-- Helper routines

## TexinfoTranslator.init_settings#call:elements.update~1/arg:{ 'title': self.settings.title, 'author': self.settings.author, 'filename': self.settings.texinfo_filename, 'release': self.escape(self.builder.config.release), 'project': self.escape(self.builder.config.project), 'copyright': self.escape(self.builder.config.copyright), 'date': self.escape(self.builder.config.today or format_date(self.builder.config.today_fmt or _('%b %d, %Y'), language=self.builder.config.language)) }/key:title {lead}
if empty, the title is set to the first section title

## TexinfoTranslator.init_settings#call:elements.update~1/arg:{ 'title': self.settings.title, 'author': self.settings.author, 'filename': self.settings.texinfo_filename, 'release': self.escape(self.builder.config.release), 'project': self.escape(self.builder.config.project), 'copyright': self.escape(self.builder.config.copyright), 'date': self.escape(self.builder.config.today or format_date(self.builder.config.today_fmt or _('%b %d, %Y'), language=self.builder.config.language)) }/key:filename {lead}
if empty, use basename of input file

## TexinfoTranslator.init_settings#assign:title {lead}
title

## TexinfoTranslator.init_settings#if:not elements['filename'] {lead}
filename

## TexinfoTranslator.init_settings#if:self.settings.texinfo_dir_entry {lead}
direntry

## TexinfoTranslator.init_settings#call:elements.update~2 {lead}
allow the user to override them all

## TexinfoTranslator.collect_node_names {doc}
Generates a unique id for each section.

        Assigns the attribute ``node_name`` to each section.

## TexinfoTranslator.collect_node_names#assign:self.document['node_name'] {lead}
must have a "Top" node

## TexinfoTranslator.collect_node_names#assign:self.indices {lead}
each index is a node

## TexinfoTranslator.collect_node_names#for:section in self.document.traverse(nodes.section) {lead}
each section is also a node

## TexinfoTranslator.collect_node_menus {doc}
Collect the menu entries for each "node" section.

## TexinfoTranslator.collect_node_menus#assign:title {lead}
try to find a suitable "Top" node

## TexinfoTranslator.collect_node_menus#for:name, content in self.indices {lead}
handle the indices

## TexinfoTranslator.collect_rellinks {doc}
Collect the relative links (next, previous, up) for each "node".

## TexinfoTranslator.collect_rellinks#for:id, entries in node_menus.items()~2 {lead}
up's

## TexinfoTranslator.collect_rellinks#for:id, entries in node_menus.items()~3 {lead}
next's and prev's

## TexinfoTranslator.collect_rellinks#for:id, entries in node_menus.items()~3/for:i, id in enumerate(entries)/if:i != 0 {lead}
First child's prev is empty

## TexinfoTranslator.collect_rellinks#for:id, entries in node_menus.items()~3/for:i, id in enumerate(entries)/if:i != len(entries) - 1 {lead}
Last child's next is empty

## TexinfoTranslator.collect_rellinks#try {lead}
top's next is its first child

## TexinfoTranslator.escape {lead}
-- Escaping
Which characters to escape depends on the context.  In some cases,
namely menus and node names, it's not possible to escape certain
characters.

## TexinfoTranslator.escape {doc}
Return a string with Texinfo command characters escaped.

## TexinfoTranslator.escape#assign:s~4 {lead}
prevent `` and '' quote conversion

## TexinfoTranslator.escape_arg {doc}
Return an escaped string suitable for use as an argument
        to a Texinfo command.

## TexinfoTranslator.escape_arg#assign:s~2 {lead}
commas are the argument delimiters

## TexinfoTranslator.escape_arg#assign:s~3 {lead}
normalize white space

## TexinfoTranslator.escape_id {doc}
Return an escaped string suitable for node names and anchors.

## TexinfoTranslator.escape_id#if:re.search('[^ .]', s)/assign:s {lead}
remove DOTs if name contains other characters

## TexinfoTranslator.escape_menu {doc}
Return an escaped string suitable for menu entries.

## TexinfoTranslator.ensure_eol {doc}
Ensure the last line in body is terminated by new line.

## TexinfoTranslator.add_menu_entries#for:entry in entries/try {lead}
special formatting for entries that are divided by an em-dash

## TexinfoTranslator.add_menu_entries#for:entry in entries/try/except:TypeError/assign:parts {lead}
could be a gettext proxy

## TexinfoTranslator.tex_image_length#if:not match/return {lead}
fallback

## TexinfoTranslator.tex_image_length#if:not unit or unit == "px"/return {lead}
pixels: let TeX alone

## TexinfoTranslator.tex_image_length#if:not unit or unit == "px"/elif:unit == "%"/assign:res {lead}
a4paper: textwidth=418.25368pt

## TexinfoTranslator.collect_indices#assign:domain {lead}
only add the main Index if it's not empty

## TexinfoTranslator.collect_footnotes {lead}
this is copied from the latex writer
TODO: move this to sphinx.util

## TexinfoTranslator.get_short_id {lead}
-- xref handling

## TexinfoTranslator.get_short_id {doc}
Return a shorter 'id' associated with ``id``.

## TexinfoTranslator.get_short_id#try {lead}
Shorter ids improve paragraph filling in places
that the id is hidden by Emacs.

## TexinfoTranslator.visit_document {lead}
-- Visiting

## TexinfoTranslator.visit_Text#if:self.escape_hyphens/assign:s {lead}
prevent "--" and "---" conversion

## TexinfoTranslator.visit_target {lead}
-- References

## TexinfoTranslator.visit_target#assign:parindex {lead}
postpone the labels until after the sectioning command

## TexinfoTranslator.visit_target#try/try/except:IndexError/assign:next {lead}
last node in parent, look at next after parent
(for section of equal level)

## TexinfoTranslator.visit_reference#if:isinstance(node.parent, (nodes.title, addnodes.desc_type)) {lead}
an xref's target is displayed in Info so we ignore a few
cases for the sake of appearance

## TexinfoTranslator.visit_reference#if:uri.startswith('mailto:')/elif:uri.startswith('#')/assign:id {lead}
references to labels in the same document

## TexinfoTranslator.visit_reference#if:uri.startswith('mailto:')/elif:uri.startswith('%')/assign:hashindex {lead}
references to documents or labels inside documents

## TexinfoTranslator.visit_reference#if:uri.startswith('mailto:')/elif:uri.startswith('%')/if:hashindex == -1/assign:id {lead}
reference to the document

## TexinfoTranslator.visit_reference#if:uri.startswith('mailto:')/elif:uri.startswith('%')/if:hashindex == -1/else/assign:id {lead}
reference to a label

## TexinfoTranslator.visit_reference#if:uri.startswith('mailto:')/elif:uri.startswith('info:')/assign:uri~1 {lead}
references to an external Info file

## TexinfoTranslator.visit_paragraph {lead}
-- Blocks

## TexinfoTranslator.visit_strong {lead}
-- Inline

## TexinfoTranslator.visit_footnote {lead}
-- Footnotes

## TexinfoTranslator.visit_footnote_reference#call:footnode.walkabout {lead}
footnotes are repeated for each reference

## TexinfoTranslator.visit_bullet_list {lead}
-- Lists

## TexinfoTranslator.visit_enumerated_list#assign:enum {lead}
doesn't support Roman numerals

## TexinfoTranslator.visit_option_list {lead}
-- Option List

## TexinfoTranslator.visit_definition_list {lead}
-- Definitions

## TexinfoTranslator.visit_term#for:n in node[::] {lead}
anchors and indexes need to go in front

## TexinfoTranslator.visit_table {lead}
-- Tables

## TexinfoTranslator.visit_field_list {lead}
-- Field Lists

## TexinfoTranslator.visit_admonition {lead}
-- Admonitions

## TexinfoTranslator.visit_docinfo {lead}
-- Misc

## TexinfoTranslator.visit_topic#if:'contents' in node.get('classes', []) {lead}
ignore TOC's since we have to have a "menu" anyway

## TexinfoTranslator.visit_image#if:node['uri'] in self.builder.images/else/if:self.ignore_missing_images {lead}
missing image!

## TexinfoTranslator.visit_image#if:uri.find('://') != -1/return {lead}
ignore remote images

## TexinfoTranslator.visit_image#assign:width {lead}
width and height ignored in non-tex output

## TexinfoTranslator.visit_productionlist {lead}
-- Sphinx specific

## TexinfoTranslator.visit_index#if:isinstance(node.parent, nodes.paragraph) {lead}
terminate the line but don't prevent paragraph breaks

## TexinfoTranslator.visit_start_of_file#call:self.next_section_ids.add {lead}
add a document target

## TexinfoTranslator.visit_desc {lead}
-- Desc

## TexinfoTranslator.visit_desc_signature#try {lead}
use the full name of the objtype for the category

## TexinfoTranslator.visit_desc_signature#assign:category {lead}
by convention, the deffn category should be capitalized like a title

## TexinfoTranslator.visit_desc_parameter#assign:text~2 {lead}
replace no-break spaces with normal ones

## TexinfoTranslator.visit_desc_annotation#assign:txt {lead}
Try to avoid duplicating info already displayed by the deffn category.
e.g.
    @deffn {Class} Foo
    -- instead of --
    @deffn {Class} class Foo
