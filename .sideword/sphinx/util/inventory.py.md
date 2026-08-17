---
style: plain
---

## <module> {doc}

    sphinx.util.inventory
    ~~~~~~~~~~~~~~~~~~~~~

    Inventory utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.builders {lead}
For type annotation

## InventoryFileReader {doc}
A file reader for inventory file.

    This reader supports mixture of texts and compressed texts.
    

## InventoryFile.load_v1#for:line in stream.readlines()/if:type == 'mod' {lead}
version 1 did not add anchors to the location

## InventoryFile.load_v2#for:line in stream.read_compressed_lines()/assign:m {lead}
be careful to handle names with embedded spaces correctly

## InventoryFile.load_v2#for:line in stream.read_compressed_lines()/if:':' not in type/continue {lead}
wrong type value. type should be in the form of "{domain}:{objtype}"

Note: To avoid the regex DoS, this is implemented in python (refs: #8175)

## InventoryFile.load_v2#for:line in stream.read_compressed_lines()/if:type == 'py:module' and type in invdata and name in invdata[type]/continue {lead}
due to a bug in 1.1 and below,
two inventory entries are created
for Python modules, and the first
one is correct

## InventoryFile.dump#with:open(os.path.join(filename), 'wb')/call:f.write~1 {lead}
header

## InventoryFile.dump#with:open(os.path.join(filename), 'wb')/assign:compressor {lead}
body

## InventoryFile.dump#with:open(os.path.join(filename), 'wb')/for:domainname, domain in sorted(env.domains.items())/for:name, dispname, typ, docname, anchor, prio in sorted(domain.get_objects())/if:anchor.endswith(name)/assign:anchor {lead}
this can shorten the inventory by as much as 25%
