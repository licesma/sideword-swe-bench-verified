---
style: plain
---

## default_sort_key#if:iterable(item, exclude=str)/if:isinstance(item, dict)/else/assign:args {lead}
e.g. tuple, list

## default_sort_key#if:iterable(item, exclude=str)/if:unordered/assign:args {lead}
e.g. dict, set

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/except:SympifyError/pass {lead}
e.g. lambda x: x

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/else/if:isinstance(item, Basic)/return {lead}
e.g int -> Integer

## default_sort_key#if:iterable(item, exclude=str)/else/if:not isinstance(item, str)/try/else/if:isinstance(item, Basic) {post}
e.g. UndefinedFunction

## default_sort_key#if:iterable(item, exclude=str)/else/assign:cls_index, args {lead}
e.g. str

## _node_count#if:e.is_Float {lead}
this not only counts nodes, it affirms that the
args are Basic (i.e. have an args property). If
some object has a non-Basic arg, it needs to be
fixed since it is intended that all Basic args
are of Basic type (though this is not easy to enforce).

## _nodes {doc}

    A helper for ordered() which returns the node count of ``e`` which
    for Basic objects is the number of Basic nodes in the expression tree
    but for other objects is 1 (unless the object is an iterable or dict
    for which the sum of nodes is returned).
    
