---
style: plain
---

## <module> {doc}

Utility functions for generating "lorem ipsum" Latin text.


## sentence {doc}

    Returns a randomly generated sentence of lorem ipsum text.

    The first word is capitalized, and the sentence ends in either a period or
    question mark. Commas are added at random.
    

## sentence#assign:sections {lead}
Determine the number of comma-separated sections and number of words in
each section for this sentence.

## sentence#return {lead}
Convert to sentence case and add end punctuation.

## paragraph {doc}

    Returns a randomly generated paragraph of lorem ipsum text.

    The paragraph consists of between 1 and 4 sentences, inclusive.
    

## paragraphs {doc}

    Returns a list of paragraphs as returned by paragraph().

    If `common` is True, then the first paragraph will be the standard
    'lorem ipsum' paragraph. Otherwise, the first paragraph will be random
    Latin text. Either way, subsequent paragraphs will be random Latin text.
    

## words {doc}

    Returns a string of `count` lorem ipsum words separated by a single space.

    If `common` is True, then the first 19 words will be the standard
    'lorem ipsum' words. Otherwise, all words will be selected randomly.
    
