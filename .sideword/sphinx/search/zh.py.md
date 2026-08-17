---
style: plain
---

## <module> {doc}
Chinese search language: includes routine to split words.

## SearchChinese {doc}

    Chinese search implementation
    

## SearchChinese.stem#assign:should_not_be_stemmed {lead}
Don't stem Latin words that are long enough to be relevant for search
if not stemmed, but would be too short after being stemmed
avoids some issues with acronyms
