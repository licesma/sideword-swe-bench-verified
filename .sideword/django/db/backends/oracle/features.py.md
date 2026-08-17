---
style: plain
---

## DatabaseFeatures.allows_group_by_lob {lead}
Oracle crashes with "ORA-00932: inconsistent datatypes: expected - got
BLOB" when grouping by LOBs (#24096).

## DatabaseFeatures.supports_select_for_update_with_limit {lead}
select for update with limit can be achieved on Oracle, but not with the current backend.

## DatabaseFeatures.ignores_table_name_case {lead}
Oracle doesn't ignore quoted identifiers case but the current backend
does by uppercasing all identifiers.

## DatabaseFeatures.django_test_expected_failures#item:'annotations.tests.NonAggregateAnnotationTestCase.test_custom_functions' {lead}
A bug in Django/cx_Oracle with respect to string handling (#23843).
