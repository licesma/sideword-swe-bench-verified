---
style: plain
---

## <module> {lead~1}
taken from https://github.com/llimllib/pymag-trees/blob/master/buchheim.py
with slight modifications

## <module> {lead~2}
           DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
                   Version 2, December 2004

Copyright (C) 2004 Sam Hocevar <sam@hocevar.net>

Everyone is permitted to copy and distribute verbatim or modified
copies of this license document, and changing it is allowed as long
as the name is changed.

           DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
  TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION

## <module>#import:numpy {lead}
 0. You just DO WHAT THE FUCK YOU WANT TO.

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
http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.16.8757&rep=rep1&type=pdf
