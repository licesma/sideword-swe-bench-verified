---
style: plain
---

## <module> {doc}
Inference in propositional logic

## satisfiable#if:algorithm is None or algorithm == "pycosat"/if:pycosat is not None/else/assign:algorithm {lead}
Silently fall back to dpll2 if pycosat
is not installed

## KB {doc}
Base class for all knowledge bases

## PropKB {doc}
A KB for Propositional Logic.  Inefficient, with no indexing.
