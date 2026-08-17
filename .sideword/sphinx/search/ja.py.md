---
style: sphinx
---

## <module> {doc}

    sphinx.search.ja
    ~~~~~~~~~~~~~~~~

    Japanese search language: includes routine to split words.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:os {lead}
Python Version of TinySegmenter
(http://chasen.org/~taku/software/TinySegmenter/)
TinySegmenter is super compact Japanese tokenizer.

TinySegmenter was originally developed by Taku Kudo <taku(at)chasen.org>.
Python Version was developed by xnights <programming.magic(at)gmail.com>.
For details, see http://programming-magic.com/?id=170

## BaseSplitter.split {doc}

        :param str input:
        :return:
        :rtype: list[str]
        

## MeCabBinder {trail}
keep backward compatibility until Sphinx-1.6

## DefaultSplitter.ctype_ {lead}
ctype_

## DefaultSplitter.ts_ {lead}
ts_

## DefaultSplitter.split {lead}
segment

## DefaultSplitter.split#for:i in range(4, len(seg) - 3)/assign:score~33 {lead}
          score += self.ts_(self.TC5__, c4 + c5 + c6)

## TinySegmenter {trail}
keep backward compatibility until Sphinx-1.6

## SearchJapanese {doc}

    Japanese search implementation: uses no stemmer, but word splitting is quite
    complicated.
    
