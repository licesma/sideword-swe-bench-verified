---
style: sphinx
---

## <module> {doc}
Japanese search language: includes routine to split words.

## <module>#import:__future__ {lead}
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
        

## DefaultSplitter.ctype_ {lead}
ctype_

## DefaultSplitter.ts_ {lead}
ts_

## DefaultSplitter.split {lead}
segment

## DefaultSplitter.split#for:i in range(4, len(seg) - 3)/assign:score~33 {lead}
          score += self.ts_(self.TC5__, c4 + c5 + c6)

## SearchJapanese {doc}

    Japanese search implementation: uses no stemmer, but word splitting is quite
    complicated.
    
