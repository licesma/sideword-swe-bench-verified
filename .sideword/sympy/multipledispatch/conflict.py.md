---
style: plain
---

## supercedes {doc}
 A is consistent and strictly more specific than B 

## consistent {doc}
 It is possible for an argument list to satisfy both A and B 

## ambiguous {doc}
 A is consistent with B but neither is strictly more specific 

## ambiguities {doc}
 All signature pairs such that A is ambiguous with B 

## super_signature {doc}
 A signature that would break ambiguities 

## edge {doc}
 A should be checked before B

    Tie broken by tie_breaker, defaults to ``hash``
    

## ordering {doc}
 A sane ordering of signatures to check, first to last

    Topoological sort of edges as given by ``edge`` and ``supercedes``
    
