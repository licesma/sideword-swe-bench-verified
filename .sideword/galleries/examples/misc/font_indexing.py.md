---
style: plain
---

## <module> {doc}

=============
Font indexing
=============

This example shows how the font tables relate to one another.


## coded {lead}
make a charname to charcode and glyphind dictionary

## <module>#for:ccode, glyphind in codes/assign:glyphd[name] {post}
print(glyphind, ccode, hex(int(ccode)), name)
