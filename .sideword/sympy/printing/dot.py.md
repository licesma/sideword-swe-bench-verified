---
style: plain
---

## purestr {lead}
XXX: Why not just use srepr()?

## purestr {doc}
 A string that follows obj = type(obj)(*obj.args) exactly 

## dotedges#if:atom(expr)/else/assign:expr_str {lead}
TODO: This is quadratic in complexity (purestr(expr) already
contains [purestr(arg) for arg in expr.args]).

## dotprint#call:graphstyle.update {lead}
repeat works by adding a signature tuple to the end of each node for its
position in the graph. For example, for expr = Add(x, Pow(x, 2)), the x in the
Pow will have the tuple (1, 0), meaning it is expr.args[1].args[0].
