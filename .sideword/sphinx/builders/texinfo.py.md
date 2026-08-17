---
style: plain
---

## <module> {doc}

    sphinx.builders.texinfo
    ~~~~~~~~~~~~~~~~~~~~~~~

    Texinfo builder.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## TexinfoBuilder {doc}

    Builds Texinfo output to create Info documentation.
    

## TexinfoBuilder.get_outdated_docs#return {trail}
for now

## TexinfoBuilder.get_relative_uri#return {lead}
ignore source path

## TexinfoBuilder.titles {lead}
assign subdirs to titles

## TexinfoBuilder.assemble_doctree#if:toctree_only/assign:new_tree~1 {lead}
extract toctree nodes from the tree and put them in a
fresh document

## TexinfoBuilder.assemble_doctree#for:pendingnode in largetree.traverse(addnodes.pending_xref) {lead}
TODO: add support for external :ref:s

## default_texinfo_documents {doc}
 Better default texinfo_documents settings. 
