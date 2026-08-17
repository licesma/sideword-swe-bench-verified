---
style: plain
---

## <module> {doc}

    sphinx.transforms.compact_bullet_list
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Docutils transforms used by Sphinx when reading documents.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## RefOnlyListChecker {doc}
Raise `nodes.NodeFound` if non-simple list item is encountered.

    Here 'simple' means a list item containing only a paragraph with a
    single reference in it.
    

## RefOnlyListChecker.invisible_visit {doc}
Invisible nodes should be ignored.

## RefOnlyBulletListTransform {doc}
Change refonly bullet lists to use compact_paragraphs.

    Specifically implemented for 'Indices and Tables' section, which looks
    odd when html_compact_lists is false.
    

## RefOnlyBulletListTransform.apply.check_refonly_list {doc}
Check for list with only references in it.
