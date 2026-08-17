---
style: plain
---

## <module> {doc}

    sphinx.search.zh
    ~~~~~~~~~~~~~~~~

    Chinese search language: includes routine to split words.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## SearchChinese {doc}

    Chinese search implementation
    

## SearchChinese.stem#assign:should_not_be_stemmed {lead}
Don't stem Latin words that are long enough to be relevant for search
if not stemmed, but would be too short after being stemmed
avoids some issues with acronyms
