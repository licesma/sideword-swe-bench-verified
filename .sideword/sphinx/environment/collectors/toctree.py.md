---
style: plain
---

## <module> {doc}
Toctree collector for sphinx.environment.

## TocTreeCollector.process_doc {doc}
Build a TOC from the doctree and store it in the inventory.

## TocTreeCollector.process_doc#assign:numentries/item:0 {trail}
nonlocal again...

## TocTreeCollector.process_doc.build_toc#assign:entries {lead}
list of table of contents entries

## TocTreeCollector.process_doc.build_toc#assign:memo_parents {lead}
cache of parents -> list item

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section) {lead}
find all toctree nodes in this section and add them
to the toc (just copying the toctree node which is then
resolved in self.get_and_resolve_doctree)

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/assign:visitor {lead}
copy the contents of the section title, but without references
and unnecessary stuff

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/assign:reference {lead}
make these nodes:
list_item -> compact_paragraph -> reference

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, addnodes.only) {lead}
Wrap items under an ``.. only::`` directive in a node for
post-processing

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element) {lead}
check within the section for other node types

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/call:TocTree(app.env).note {lead}
important: do the inventory stuff

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc) {lead}
add object signatures within a section to the ToC

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc)/for:sig_node in toctreenode/if:not sig_node.get('_toc_name', '') {lead}
Skip if no name set

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc)/for:sig_node in toctreenode/if:sig_node.parent.get('nocontentsentry') {lead}
Skip if explicitly disabled

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc)/for:sig_node in toctreenode/assign:ids {lead}
Skip entries with no ID (e.g. with :noindex: set)

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc)/for:sig_node in toctreenode/assign:memo_parents[sig_node['_toc_parts']] {lead}
Cache parents tuple

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in sectionnode.findall()/if:isinstance(toctreenode, addnodes.toctree)/elif:isinstance(toctreenode, addnodes.desc)/for:sig_node in toctreenode/if:parents and parents in memo_parents {lead}
Nest children within parents

## TocTreeCollector.assign_section_numbers {doc}
Assign a section number to each heading under a numbered toctree.

## TocTreeCollector.assign_section_numbers#assign:rewrite_needed {lead}
a list of all docnames whose section numbers changed

## TocTreeCollector.assign_section_numbers._walk_toc#for:subnode in node.children {lead}
titlenode is the title of the document, it will get assigned a
secnumber too, so that it shows up in next/prev/parent rellinks

## TocTreeCollector.assign_section_numbers._walk_toc#for:subnode in node.children/if:isinstance(subnode, nodes.bullet_list)/elif:isinstance(subnode, addnodes.only)/call:_walk_toc {lead}
at this stage we don't know yet which sections are going
to be included; just include all of them, even if it leads
to gaps in the numbering

## TocTreeCollector.assign_section_numbers._walk_toctree#for:(_title, ref) in toctreenode['entries']/if:url_re.match(ref) or ref == 'self'/continue {lead}
don't mess with those

## TocTreeCollector.assign_section_numbers#for:docname in env.numbered_toctrees/for:toctreenode in doctree.findall(addnodes.toctree)/if:depth/assign:numstack {lead}
every numbered toctree gets new numbering

## TocTreeCollector.assign_figure_numbers {doc}
Assign a figure number to each figure under a numbered toctree.

## TocTreeCollector.assign_figure_numbers.get_figtype#for:domain in env.domains.values()/if:domain.name == 'std' and not domain.get_numfig_title(node)/continue {lead}
Skip if uncaptioned node

## TocTreeCollector.assign_figure_numbers._walk_doctree#for:subnode in doctree.children/if:isinstance(subnode, nodes.section)/elif:isinstance(subnode, addnodes.toctree)/for:_title, subdocname in subnode['entries']/if:url_re.match(subdocname) or subdocname == 'self'/continue {lead}
don't mess with those

## TocTreeCollector.assign_figure_numbers._walk_doctree#for:subnode in doctree.children/if:isinstance(subnode, nodes.section)/elif:isinstance(subnode, addnodes.toctree)/for:_title, subdocname in subnode['entries']/if:subdocname in generated_docnames/continue {lead}
or these

## _make_anchor_name#if:not num_entries[0]/assign:anchorname {lead}
for the very first toc entry, don't add an anchor
as it is the file's title anyway
