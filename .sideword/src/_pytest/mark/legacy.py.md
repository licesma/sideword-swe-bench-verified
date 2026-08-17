---
style: plain
---

## <module> {doc}

this is a place where we put datastructures used by legacy apis
we hope ot remove


## MarkMapping {doc}
Provides a local mapping for markers where item access
    resolves to True if the marker is present. 

## KeywordMapping {doc}
Provides a local mapping for keywords.
    Given a list of names, map any substring of one of these names to True.
    

## KeywordMapping.from_item#import:pytest {lead}
Add the names of the current item and any parent items

## KeywordMapping.from_item#call:mapped_names.update~1 {lead}
Add the names added as extra keywords to current or parent items

## KeywordMapping.from_item#if:hasattr(item, "function") {lead}
Add the names attached to the current function through direct assignment

## KeywordMapping.from_item#call:mapped_names.update~2 {lead}
add the markers to the keywords as we no longer handle them correctly

## matchmark {doc}
Tries to match on any marker names, attached to the given colitem.

## matchkeyword {doc}
Tries to match given keyword expression to given collector item.

    Will match on the name of colitem, including the names of its parents.
    Only matches names of items which are either a :class:`Class` or a
    :class:`Function`.
    Additionally, matches on names in the 'extra_keyword_matches' set of
    any item, as well as names directly assigned to test functions.
    

## matchkeyword#if:" " not in keywordexpr/return {lead}
special case to allow for simple "-k pass" and "-k 1.3"
