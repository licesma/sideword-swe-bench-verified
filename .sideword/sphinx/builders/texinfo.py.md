---
style: plain
---

## <module> {doc}
Texinfo builder.

## TexinfoBuilder {doc}

    Builds Texinfo output to create Info documentation.
    

## TexinfoBuilder.get_outdated_docs#return {trail}
for now

## TexinfoBuilder.get_relative_uri#return {lead}
ignore source path

## TexinfoBuilder.titles {lead}
assign subdirs to titles

## TexinfoBuilder.write#for:entry in self.document_data/with:progress_message(__("writing"))/with:warnings.catch_warnings()/assign:settings {lead}
DeprecationWarning: The frontend.OptionParser class will be replaced
by a subclass of argparse.ArgumentParser in Docutils 0.21 or later.

## TexinfoBuilder.assemble_doctree#if:toctree_only/assign:new_tree~1 {lead}
extract toctree nodes from the tree and put them in a
fresh document

## TexinfoBuilder.assemble_doctree#for:pendingnode in largetree.findall(addnodes.pending_xref) {lead}
TODO: add support for external :ref:s

## default_texinfo_documents {doc}
 Better default texinfo_documents settings. 
