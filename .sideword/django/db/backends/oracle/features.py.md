---
style: plain
---

## DatabaseFeatures.can_introspect_default {trail}
Pending implementation by an interested person.

## DatabaseFeatures.supports_select_for_update_with_limit {lead}
select for update with limit can be achieved on Oracle, but not with the current backend.

## DatabaseFeatures.ignores_quoted_identifier_case {lead}
Oracle doesn't ignore quoted identifiers case but the current backend
does by uppercasing all identifiers.

## DatabaseFeatures.introspected_boolean_field_type {doc}

        Some versions of Oracle -- we've seen this on 11.2.0.1 and suspect
        it goes back -- have a weird bug where, when an integer column is
        added to an existing table with a default, its precision is later
        reported on introspection as 0, regardless of the real precision.
        For Django introspection, this means that such columns are reported
        as IntegerField even if they are really BigIntegerField or BooleanField.

        The bug is solved in Oracle 11.2.0.2 and up.
        
