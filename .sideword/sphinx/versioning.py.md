---
style: sphinx
---

## <module> {doc}

    sphinx.versioning
    ~~~~~~~~~~~~~~~~~

    Implements the low-level algorithms Sphinx uses for the versioning of
    doctrees.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## VERSIONING_RATIO {lead}
anything below that ratio is considered equal/changed

## add_uids {doc}
Add a unique id to every node in the `doctree` which matches the
    condition and yield the nodes.

    :param doctree:
        A :class:`docutils.nodes.document` instance.

    :param condition:
        A callable which returns either ``True`` or ``False`` for a given node.
    

## merge_doctrees {doc}
Merge the `old` doctree with the `new` one while looking at nodes
    matching the `condition`.

    Each node which replaces another one or has been added to the `new` doctree
    will be yielded.

    :param condition:
        A callable which returns either ``True`` or ``False`` for a given node.
    

## merge_doctrees#for:old_node, new_node in zip_longest(old_iter, new_iter) {lead}
compare the nodes each doctree in order

## merge_doctrees#for:old_node, new_node in zip_longest(old_iter, new_iter)/if:not getattr(old_node, 'uid', None)/assign:old_node.uid {lead}
maybe config.gettext_uuid has been changed.

## merge_doctrees#for:old_node, new_node in product(old_nodes, new_nodes) {lead}
calculate the ratios for each unequal pair of nodes, should we stumble
on a pair which is equal we set the uid and add it to the seen ones

## merge_doctrees#assign:ratios~2 {lead}
choose the old node with the best ratio for each new node and set the uid
as long as the ratio is under a certain value, in which case we consider
them not changed but different

## merge_doctrees#for:new_node in set(new_nodes) - seen {lead}
create new uuids for any new node we left out earlier, this happens
if one or more nodes are simply added.

## get_ratio {doc}
Return a "similarity ratio" (in percent) representing the similarity
    between the two strings where 0 is equal and anything above less than equal.
    

## levenshtein_distance {doc}
Return the Levenshtein edit distance between two strings *a* and *b*.

## UIDTransform {doc}
Add UIDs to doctree for versioning.

## UIDTransform.apply#if:env.versioning_compare/try {lead}
get old doctree

## UIDTransform.apply#if:not env.versioning_compare or old_doctree is None {lead}
add uids for versioning
