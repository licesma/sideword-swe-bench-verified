---
style: plain
---

## make_hashable {doc}

    Attempt to make value hashable or raise a TypeError if it fails.

    The returned value should generate the same hash for equal values.
    

## make_hashable#try {lead}
Try hash to avoid converting a hashable iterable (e.g. string, frozenset)
to a tuple.

## make_hashable#try/except:TypeError/raise {lead}
Non-hashable, non-iterable.
