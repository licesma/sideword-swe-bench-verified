---
style: plain
---

## <module> {doc}

    sphinx.builders.xml
    ~~~~~~~~~~~~~~~~~~~

    Docutils-native XML and pseudo-XML builders.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## XMLBuilder {doc}

    Builds Docutils-native XML.
    

## XMLBuilder.get_outdated_docs#for:docname in self.env.found_docs/try~2/except:OSError/pass {lead}
source doesn't exist anymore

## XMLBuilder.write_doc#assign:doctree {lead}
work around multiple string % tuple issues in docutils;
replace tuples in attribute values with lists

## PseudoXMLBuilder {doc}

    Builds pseudo-XML for display purposes.
    
