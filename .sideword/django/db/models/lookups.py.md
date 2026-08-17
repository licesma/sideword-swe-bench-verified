---
style: plain
---

## Lookup.__init__#if:bilateral_transforms/import:django.db.models.sql.query {lead~1}
Warn the user as soon as possible if they are trying to apply
a bilateral transformation on a nested QuerySet: that won't work.

## Lookup.__init__#if:bilateral_transforms/import:django.db.models.sql.query {lead~2}
avoid circular import

## Lookup.process_lhs#if:isinstance(lhs, Lookup)/assign:sql {lead}
Wrapped in parentheses to respect operator precedence.

## Lookup.process_rhs#if:self.bilateral_transforms/if:self.rhs_is_direct_value()/assign:value {lead}
Do not call get_db_prep_lookup here as the value will be
transformed before being used for lookup

## Lookup.process_rhs#if:hasattr(value, 'as_sql')/if:sql and sql[0] != '(' {lead}
Ensure expression is wrapped in parentheses to respect operator
precedence but avoid double wrapping as it can be misinterpreted
on some backends (e.g. subqueries on SQLite).

## Lookup.as_oracle#assign:wrapped {lead}
Oracle doesn't allow EXISTS() and filters to be compared to another
expression unless they're wrapped in a CASE WHEN.

## Lookup.select_format#if:not compiler.connection.features.supports_boolean_expr_in_select_clause {lead}
Wrap filters with a CASE WHEN expression if a database backend
(e.g. Oracle) doesn't support boolean expression in SELECT or GROUP
BY list.

## Transform {doc}

    RegisterLookupMixin() is first so that get_lookup() and get_transform()
    first examine self and then check output_field.
    

## FieldGetDbPrepValueMixin {doc}

    Some lookups require Field.get_db_prep_value() to be called on their
    inputs.
    

## FieldGetDbPrepValueMixin.get_db_prep_lookup#assign:field {lead}
For relational fields, use the 'target_field' attribute of the
output_field.

## FieldGetDbPrepValueIterableMixin {doc}

    Some lookups require Field.get_db_prep_value() to be called on each value
    in an iterable.
    

## FieldGetDbPrepValueIterableMixin.get_prep_lookup#for:rhs_value in self.rhs/if:hasattr(rhs_value, 'resolve_expression')/pass {lead}
An expression will be handled by the database but can coexist
alongside real values.

## FieldGetDbPrepValueIterableMixin.process_rhs#if:self.rhs_is_direct_value()/return {lead}
rhs should be an iterable of values. Use batch_process_rhs()
to prepare/transform those values.

## FieldGetDbPrepValueIterableMixin.batch_process_rhs#assign:sql, params {lead}
The params list may contain expressions which compile to a
sql/param pair. Zip them to get sql and param pairs that refer to the
same argument and attempt to replace them with the result of
compiling the param step.

## PostgresOperatorLookup {doc}
Lookup defined by operators on PostgreSQL.

## Exact.as_sql#if:isinstance(self.rhs, bool) and getattr(self.lhs, 'conditional', False) and connection.ops.conditional_expression_supported_in_where_clause(self.lhs) {lead}
Avoid comparison against direct rhs if lhs is a boolean value. That
turns "boolfield__exact=True" into "WHERE boolean_field" instead of
"WHERE boolean_field = True" when allowed.

## IntegerFieldFloatRounding {doc}

    Allow floats to work as query values for IntegerField. Without this, the
    decimal portion of the float would always be discarded.
    

## In.process_rhs#if:self.rhs_is_direct_value()/try {lead}
Remove None from the list as NULL is never equal to anything.

## In.process_rhs#if:self.rhs_is_direct_value()/try/except:TypeError {trail}
Unhashable items in self.rhs

## In.process_rhs#if:self.rhs_is_direct_value()/assign:sqls, sqls_params {lead}
rhs should be an iterable; use batch_process_rhs() to
prepare/transform those values.

## In.process_rhs#if:self.rhs_is_direct_value()/else/import:django.db.models.sql.query {lead}
avoid circular import

## In.split_parameter_list_as_sql#assign:max_in_list_size {lead}
This is a special case for databases which limit the number of
elements which can appear in an 'IN' clause.

## PatternLookup.get_rhs_op#if:hasattr(self.rhs, 'as_sql') or self.bilateral_transforms {lead}
Assume we are in startswith. We need to produce SQL like:
    col LIKE %s, ['thevalue%']
For python values we can (and should) do that directly in Python,
but if the value is for example reference to other column, then
we need to add the % pattern match to the lookup by something like
    col LIKE othercol || '%%'
So, for Python values we don't need any special pattern, but for
SQL reference values or SQL transformations we need the correct
pattern added.

## YearLookup.as_sql#if:self.rhs_is_direct_value() {lead}
Avoid the extract operation if the rhs is a direct value to allow
indexes to be used.

## YearLookup.as_sql#if:self.rhs_is_direct_value()/assign:lhs_sql, params {lead}
Skip the extract part by directly using the originating field,
that is self.lhs.lhs.

## UUIDTextMixin {doc}

    Strip hyphens from a value when filtering a UUIDField on backends without
    a native datatype for UUID.
    
