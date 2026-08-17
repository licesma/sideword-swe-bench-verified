---
style: plain
---

## <module> {doc}
 Update the ``ask_generated.py`` file.

This must be run each time ``known_facts()`` in ``assumptions.facts`` module
is changed.

Should be run from sympy root directory.

$ python bin/ask_update.py


## <module>#import:os {lead}
hook in-tree SymPy into Python path, if possible

## generate_code#assign:cnf {lead}
Generate CNF of facts between known unary predicates

## generate_code#assign:keys~1 {lead}
Generate dictionary of facts between known unary predicates
