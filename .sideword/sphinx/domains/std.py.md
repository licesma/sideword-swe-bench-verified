---
style: plain
---

## <module> {doc}

    sphinx.domains.std
    ~~~~~~~~~~~~~~~~~~

    The standard domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## option_desc_re {lead}
RE for option descriptions

## token_re {lead}
RE for grammar tokens

## GenericObject {doc}

    A generic x-ref directive registered with Sphinx.add_object_type().
    

## GenericObject.handle_signature#if:self.parse_node/else/assign:name {lead}
normalize whitespace like XRefRole does

## GenericObject.add_target_and_index#assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## GenericObject.make_old_id {doc}
Generate old styled node_id for generic objects.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## EnvVarXRefRole {doc}

    Cross-referencing role for environment variables (adds an index entry).
    

## Target {doc}

    Generic target for user-defined cross-reference types.
    

## Target.run#assign:fullname {lead}
normalize whitespace in fullname like XRefRole does

## Target.run#assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## Target.make_old_id {doc}
Generate old styled node_id for targets.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## Cmdoption {doc}

    Description of a command-line option (.. option).
    

## Cmdoption.handle_signature {doc}
Transform an option description into RST nodes.

## Cmdoption.add_target_and_index#if:currprogram {lead}
create an index entry

## Cmdoption.make_old_id {doc}
Generate old styled node_id for cmdoption.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## Program {doc}

    Directive to name the program for which options are documented.
    

## split_term_classifiers#assign:parts {lead}
split line into a term and classifiers. if no classifier, None is used..

## make_glossary_term#assign:term {lead}
get a text-only representation of the term and register it
as a cross-reference target

## make_glossary_term#if:node_id/call:term['ids'].append {lead}
node_id is given from outside (mainly i18n module), use it forcedly

## make_glossary_term#if:node_id/else/if:node_id == 'term'/assign:node_id {lead}
"term" is not good for node_id.  Generate it by sequence number instead.

## make_glossary_term#assign:indexnode {lead}
add an index entry too

## Glossary {doc}

    Directive to create a glossary with cross-reference targets for :term:
    roles.
    

## Glossary.run#assign:entries {lead~1}
This directive implements a custom format of the reST definition list
that allows multiple lines of terms before the definition.  This is
easy to parse since we know that the contents of the glossary *must
be* a definition list.

## Glossary.run#assign:entries {lead~2}
first, collect single entries

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:not line {lead}
empty line -> add to last definition

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:line and not line[0].isspace() {lead}
unindented line -> a term

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:line and not line[0].isspace()/if:line.startswith('.. ') {lead}
enable comments

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:line and not line[0].isspace()/if:in_definition {lead}
first term of definition

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:line and not line[0].isspace()/if:in_definition/else {lead}
second term and following

## Glossary.run#for:line, (source, lineno) in zip(self.content, self.content.items)/if:line and not line[0].isspace()/else/if:not in_definition/assign:in_definition {lead}
first line of definition, determines indentation

## Glossary.run#assign:items {lead}
now, parse all the entries into a big definition list

## Glossary.run#for:terms, definition in entries/for:line, source, lineno in terms/assign:textnodes, sysmsg {lead}
parse the term with inline markup
classifiers (parts[1:]) will not be shown on doctree

## Glossary.run#for:terms, definition in entries/for:line, source, lineno in terms/assign:term {lead}
use first classifier as a index key

## ProductionList {doc}

    Directive to list grammar productions.
    

## ProductionList.run#assign:nl_escape_re {lead}
The backslash handling is from ObjectDescription.get_signatures

## ProductionList.run#for:rule in lines/if:subnode['tokenname']/assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## ProductionList.make_old_id {doc}
Generate old styled node_id for tokens.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## TokenXRefRole.process_link#assign:target/arg:'~' {trail}
a title-specific thing

## StandardDomain {doc}

    Domain for all objects that don't fit into another domain or are added
    via the application interface.
    

## StandardDomain.directives#key:cmdoption {trail}
old name for backwards compatibility

## StandardDomain.roles#key:token {lead}
links to tokens in grammar productions

## StandardDomain.roles#key:term {lead}
links to terms in glossary

## StandardDomain.roles#key:ref {lead}
links to headings or arbitrary labels

## StandardDomain.roles#key:numref {lead}
links to labels of numbered figures, tables and code-blocks

## StandardDomain.roles#key:keyword {lead}
links to labels, without a different title

## StandardDomain.roles#key:doc {lead}
links to documents

## StandardDomain.initial_data#key:progoptions {trail}
(program, name) -> docname, labelid

## StandardDomain.initial_data#key:objects {trail}
(type, name) -> docname, labelid

## StandardDomain.initial_data#key:labels {trail}
labelname -> docname, labelid, sectionname

## StandardDomain.initial_data#key:anonlabels {trail}
labelname -> docname, labelid

## StandardDomain.enumerable_nodes {lead}
node_class -> (figtype, title_getter)

## StandardDomain.__init__#assign:self.enumerable_nodes {lead}
set up enumerable nodes

## StandardDomain.__init__#assign:self.enumerable_nodes/arg:self.enumerable_nodes {trail}
create a copy for this instance

## StandardDomain.note_hyperlink_target {doc}
Add a hyperlink target for cross reference.

        .. warning::

           This is only for internal use.  Please don't use this from your extension.
           ``document.note_explicit_target()`` or ``note_implicit_target()`` are recommended to
           add a hyperlink target to the document.

           This only adds a hyperlink target to the StandardDomain.  And this does not add a
           node_id to node.  Therefore, it is very fragile to calling this without
           understanding hyperlink target framework in both docutils and Sphinx.

        .. versionadded:: 3.0
        

## StandardDomain.objects#return/arg:'objects' {trail}
(objtype, name) -> docname, labelid

## StandardDomain.note_object {doc}
Note a generic object for cross reference.

        .. versionadded:: 3.0
        

## StandardDomain.progoptions#return/arg:'progoptions' {trail}
(program, name) -> docname, labelid

## StandardDomain.labels#return/arg:'labels' {trail}
labelname -> docname, labelid, sectionname

## StandardDomain.anonlabels#return/arg:'anonlabels' {trail}
labelname -> docname, labelid

## StandardDomain.merge_domaindata#for:key, data in otherdata['progoptions'].items() {lead}
XXX duplicates?

## StandardDomain.process_doc#for:name, explicit in document.nametypes.items()/if:isinstance(node, nodes.target) and 'refid' in node/assign:node {lead}
indirect hyperlink targets

## StandardDomain.process_doc#for:name, explicit in document.nametypes.items()/if:node.tagname == 'footnote' or 'refuri' in node or node.tagname.startswith('desc_')/continue {lead}
ignore footnote labels, labels automatically generated from a
link and object descriptions

## StandardDomain.process_doc#for:name, explicit in document.nametypes.items()/if:node.tagname in ('section', 'rubric')/else/if:toctree and toctree.get('caption')/else/continue {lead}
anonymous-only labels

## StandardDomain.build_reference_node#if:docname == fromdocname/else/assign:contnode {lead}
set more info in contnode; in case the
get_relative_uri call raises NoUri,
the builder will then have to resolve these

## StandardDomain._resolve_ref_xref#if:node['refexplicit']/assign:docname, labelid {lead}
reference to anonymous label; the reference uses
the supplied link caption

## StandardDomain._resolve_ref_xref#if:node['refexplicit']/else/assign:docname, labelid, sectname {lead}
reference to named label; the final node will
contain the section name after the label

## StandardDomain._resolve_numref_xref#try~2/if:figname is None and '{name}' in title/else/if:'{name}' in title or 'number' in title/if:figname {lead}
new style format (cf. "Fig.{number}")

## StandardDomain._resolve_numref_xref#try~2/if:figname is None and '{name}' in title/else/if:'{name}' in title or 'number' in title/else/assign:newtitle {lead}
old style format (cf. "Fig.%s")

## StandardDomain._resolve_keyword_xref#assign:docname, labelid, _ {lead}
keywords are oddballs: they are referenced by named labels

## StandardDomain._resolve_doc_xref#assign:refdoc {lead}
directly reference to document by source name; can be absolute or relative

## StandardDomain._resolve_doc_xref#if:docname not in env.all_docs/else/if:node['refexplicit']/assign:caption {lead}
reference with explicit title

## StandardDomain.resolve_any_xref#assign:ltarget {trail}
:ref: lowercases its target automatically

## StandardDomain.resolve_any_xref#for:role in ('ref', 'option') {trail}
do not try "keyword"

## StandardDomain.resolve_any_xref#for:objtype in self.object_types {lead}
all others

## StandardDomain.get_objects#for:doc in self.env.all_docs {lead}
handle the special 'doc' reference here

## StandardDomain.get_objects#assign:non_anon_labels {lead}
add anonymous-only labels as well

## StandardDomain.get_type_name#return {lead}
never prepend "Default"

## StandardDomain.get_numfig_title {doc}
Get the title of enumerable nodes to refer them using its title

## StandardDomain.get_enumerable_node_type {doc}
Get type of enumerable nodes.

## StandardDomain.get_enumerable_node_type#if:isinstance(node, nodes.section)/elif:isinstance(node, nodes.container) and 'literal_block' in node and has_child(node, nodes.literal_block)/return {lead}
given node is a code-block having caption

## StandardDomain.get_fignumber#if:figtype == 'section'/if:builder.name == 'latex'/elif:docname not in env.toc_secnumbers/raise:ValueError {trail}
no number assigned

## StandardDomain.get_fignumber#if:figtype == 'section'/if:builder.name == 'latex'/else/if:anchorname not in env.toc_secnumbers[docname]/return {lead}
try first heading which has no anchor

## StandardDomain.get_fignumber#if:figtype == 'section'/else/try/except:(KeyError, IndexError)/raise:ValueError {lead}
target_node is found, but fignumber is not assigned.
Maybe it is defined in orphaned document.
