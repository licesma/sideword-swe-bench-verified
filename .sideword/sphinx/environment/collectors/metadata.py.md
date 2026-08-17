---
style: plain
---

## <module> {doc}

    sphinx.environment.collectors.metadata
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    The metadata collector components for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## MetadataCollector {doc}
metadata collector for sphinx.environment.

## MetadataCollector.process_doc {doc}
Process the docinfo part of the doctree as metadata.

        Keep processing minimal -- just return what docutils says.
        

## MetadataCollector.process_doc#if:len(doctree) > 0 and isinstance(doctree[0], nodes.docinfo)/for:node in doctree[0]/if:isinstance(node, nodes.authors) {lead}
nodes are multiply inherited...

## MetadataCollector.process_doc#if:len(doctree) > 0 and isinstance(doctree[0], nodes.docinfo)/for:node in doctree[0]/if:isinstance(node, nodes.authors)/elif:isinstance(node, nodes.TextElement)/assign:md[node.__class__.__name__] {lead}
other children must be TextElement
