---
style: plain
---

## <module> {doc}
Add external links to module code in Python object descriptions.

## doctree_read#for:objnode in list(doctree.findall(addnodes.desc))/for:signode in objnode/assign:info {lead}
Convert signode to a specified format

## doctree_read#for:objnode in list(doctree.findall(addnodes.desc))/for:signode in objnode/assign:uri {lead}
Call user code to resolve the link

## doctree_read#for:objnode in list(doctree.findall(addnodes.desc))/for:signode in objnode/if:not uri/continue {lead}
no source

## doctree_read#for:objnode in list(doctree.findall(addnodes.desc))/for:signode in objnode/if:uri in uris or not uri/continue {lead}
only one link per name, please
