---
style: plain
---

## dotprint#assign:graphstyle {lead}
repeat works by adding a signature tuple to the end of each node for its
position in the graph. For example, for expr = Add(x, Pow(x, 2)), the x in the
Pow will have the tuple (1, 0), meaning it is expr.args[1].args[0].
