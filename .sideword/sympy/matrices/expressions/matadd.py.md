---
style: plain
---

## MatAdd {lead}
XXX: MatAdd should perhaps not subclass directly from Add

## MatAdd.__new__#assign:args~1 {lead}
This must be removed aggressively in the constructor to avoid
TypeErrors from GenericZeroMatrix().shape
