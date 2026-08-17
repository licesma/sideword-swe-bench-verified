---
style: plain
---

## <module> {doc}
The title collector components for sphinx.environment.

## TitleCollector {doc}
title collector for sphinx.environment.

## TitleCollector.process_doc {doc}
Add a title node to the document (just copy the first section title),
        and store that title in the environment.
        

## TitleCollector.process_doc#if:'title' in doctree {lead}
explicit title set with title directive; use this only for
the <title> tag in HTML output

## TitleCollector.process_doc#for:node in doctree.findall(nodes.section) {lead}
look for first section title and use that as the title

## TitleCollector.process_doc#for:node in doctree.findall(nodes.section)/else/assign:titlenode {lead}
document has no title
