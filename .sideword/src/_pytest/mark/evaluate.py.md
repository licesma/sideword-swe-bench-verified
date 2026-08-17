---
style: plain
---

## MarkEvaluator.__bool__#return {lead}
dont cache here to prevent staleness

## MarkEvaluator._istrue#if:self._marks/for:mark in self._marks/for:expr in args/if:isinstance(expr, six.string_types)/else/if:"reason" not in mark.kwargs/assign:msg {lead}
XXX better be checked at collection time
