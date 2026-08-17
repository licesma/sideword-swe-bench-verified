---
style: plain
---

## <module> {doc}
The metadata collector components for sphinx.environment.

## MetadataCollector {doc}
metadata collector for sphinx.environment.

## MetadataCollector.process_doc {doc}
Process the docinfo part of the doctree as metadata.

        Keep processing minimal -- just return what docutils says.
        

## MetadataCollector.process_doc#if:index is None/elif:isinstance(doctree[index], nodes.docinfo)/for:node in doctree[index]/if:isinstance(node, nodes.authors) {lead}
nodes are multiply inherited...

## MetadataCollector.process_doc#if:index is None/elif:isinstance(doctree[index], nodes.docinfo)/for:node in doctree[index]/if:isinstance(node, nodes.authors)/elif:isinstance(node, nodes.TextElement)/assign:md[node.__class__.__name__] {lead}
other children must be TextElement
