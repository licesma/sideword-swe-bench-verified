---
style: plain
---

## <module> {doc}

Classes to represent the definitions of aggregate functions.


## Aggregate.get_source_fields#return {lead}
Don't return the filter expression since it's not a source field.

## Aggregate.resolve_expression#assign:c {lead}
Aggregates are not allowed in UPDATE queries, so ignore for_save

## Aggregate.resolve_expression#if:not summarize/assign:expressions {lead}
Call Aggregate.get_source_expressions() to avoid
returning self.filter and including that in this loop.

## Aggregate.resolve_expression#assign:c.default {trail}
Reset the default argument before wrapping.
