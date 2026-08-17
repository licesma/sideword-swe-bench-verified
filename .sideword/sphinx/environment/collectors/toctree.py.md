---
style: plain
---

## <module> {doc}

    sphinx.environment.collectors.toctree
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Toctree collector for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## TocTreeCollector.process_doc {doc}
Build a TOC from the doctree and store it in the inventory.

## TocTreeCollector.process_doc#assign:numentries/item:0 {trail}
nonlocal again...

## TocTreeCollector.process_doc.traverse_in_section {doc}
Like traverse(), but stay within the same section.

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section) {lead}
find all toctree nodes in this section and add them
to the toc (just copying the toctree node which is then
resolved in self.get_and_resolve_doctree)

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/assign:visitor {lead}
copy the contents of the section title, but without references
and unnecessary stuff

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/if:not numentries[0]/assign:anchorname {lead}
for the very first toc entry, don't add an anchor
as it is the file's title anyway

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/assign:reference {lead}
make these nodes:
list_item -> compact_paragraph -> reference

## TocTreeCollector.process_doc.build_toc#for:sectionnode in node/if:isinstance(sectionnode, nodes.section)/elif:isinstance(sectionnode, nodes.Element)/for:toctreenode in traverse_in_section(sectionnode, addnodes.toctree)/call:TocTree(app.env).note {lead}
important: do the inventory stuff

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

## TocTreeCollector.assign_section_numbers._walk_toctree#for:(title, ref) in toctreenode['entries']/if:url_re.match(ref) or ref == 'self'/continue {lead}
don't mess with those

## TocTreeCollector.assign_section_numbers#for:docname in env.numbered_toctrees/for:toctreenode in doctree.traverse(addnodes.toctree)/if:depth/assign:numstack {lead}
every numbered toctree gets new numbering

## TocTreeCollector.assign_figure_numbers {doc}
Assign a figure number to each figure under a numbered toctree.

## TocTreeCollector.assign_figure_numbers.get_figtype#for:domain in env.domains.values()/if:domain.name == 'std' and not domain.get_numfig_title(node)/continue {lead}
Skip if uncaptioned node

## TocTreeCollector.assign_figure_numbers._walk_doctree#for:subnode in doctree.children/if:isinstance(subnode, nodes.section)/elif:isinstance(subnode, addnodes.toctree)/for:title, subdocname in subnode['entries']/if:url_re.match(subdocname) or subdocname == 'self'/continue {lead}
don't mess with those
