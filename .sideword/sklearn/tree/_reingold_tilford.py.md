---
style: plain
---

## <module> {lead}
Authors: William Mill (bill@billmill.org)
License: BSD 3 clause

## DrawTree.number {lead}
this is the number of the node in its group of siblings 1..n

## first_walk#if:len(v.children) == 0/else/call:execute_shifts {lead}
print("finished v =", v.tree, "children")

## apportion#if:w is not None/assign:vir {lead}
in buchheim notation:
i == inner; o == outer; r == right; l == left; r = +; l = -

## move_subtree#assign:wr.change {lead}
print(wl.tree, "is conflicted with", wr.tree, 'moving', subtrees,
'shift', shift)
print wl, wr, wr.number, wl.number, shift, subtrees, shift/subtrees

## execute_shifts#for:w in v.children[::-1]/assign:w.x {lead}
print("shift:", w, shift, w.change)

## ancestor#if:vil.ancestor in v.parent.children {lead}
the relevant text is at the bottom of page 7 of
"Improving Walker's Algorithm to Run in Linear Time" by Buchheim et al,
(2002)
https://citeseerx.ist.psu.edu/doc_view/pid/1f41c3c2a4880dc49238e46d555f16d28da2940d
