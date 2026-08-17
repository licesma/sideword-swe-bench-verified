---
style: plain
---

## Lookup.__init__#if:bilateral_transforms/import:django.db.models.sql.query {lead}
Warn the user as soon as possible if they are trying to apply
a bilateral transformation on a nested QuerySet: that won't work.

## Lookup.__init__#if:bilateral_transforms/import:django.db.models.sql.query/item:Query {trail}
avoid circular import

## Lookup.process_rhs#if:self.bilateral_transforms/if:self.rhs_is_direct_value()/assign:value {lead}
Do not call get_db_prep_lookup here as the value will be
transformed before being used for lookup

## Lookup.process_rhs#if:hasattr(value, 'get_compiler') {lead}
Due to historical reasons there are a couple of different
ways to produce sql here. get_compiler is likely a Query
instance and as_sql just something with as_sql. Finally the value
can of course be just plain Python value.

## Transform {doc}

    RegisterLookupMixin() is first so that get_lookup() and get_transform()
    first examine self and then check output_field.
    

## FieldGetDbPrepValueMixin {doc}

    Some lookups require Field.get_db_prep_value() to be called on their
    inputs.
    

## FieldGetDbPrepValueMixin.get_db_prep_lookup#assign:field {lead}
For relational fields, use the output_field of the 'field' attribute.

## FieldGetDbPrepValueIterableMixin {doc}

    Some lookups require Field.get_db_prep_value() to be called on each value
    in an iterable.
    

## FieldGetDbPrepValueIterableMixin.get_prep_lookup#if:hasattr(self.rhs, '_prepare')/return {lead}
A subquery is like an iterable but its items shouldn't be
prepared independently.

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

## IntegerFieldFloatRounding {doc}

    Allow floats to work as query values for IntegerField. Without this, the
    decimal portion of the float would always be discarded.
    

## In.process_rhs#if:self.rhs_is_direct_value()/try/except:TypeError {trail}
Unhashable items in self.rhs

## In.process_rhs#if:self.rhs_is_direct_value()/assign:sqls, sqls_params {lead}
rhs should be an iterable; use batch_process_rhs() to
prepare/transform those values.

## In.split_parameter_list_as_sql#assign:max_in_list_size {lead}
This is a special case for databases which limit the number of
elements which can appear in an 'IN' clause.

## PatternLookup.get_rhs_op#if:hasattr(self.rhs, 'get_compiler') or hasattr(self.rhs, 'as_sql') or self.bilateral_transforms {lead}
Assume we are in startswith. We need to produce SQL like:
    col LIKE %s, ['thevalue%']
For python values we can (and should) do that directly in Python,
but if the value is for example reference to other column, then
we need to add the % pattern match to the lookup by something like
    col LIKE othercol || '%%'
So, for Python values we don't need any special pattern, but for
SQL reference values or SQL transformations we need the correct
pattern added.

## YearComparisonLookup.as_sql#assign:lhs_sql, params {lead}
We will need to skip the extract part and instead go
directly with the originating field, that is self.lhs.lhs.

## YearExact.as_sql#assign:lhs_sql, params {lead}
We will need to skip the extract part and instead go
directly with the originating field, that is self.lhs.lhs.

## YearExact.as_sql#try/call:int {lead}
Check that rhs_params[0] exists (IndexError),
it isn't None (TypeError), and is a number (ValueError)

## YearExact.as_sql#try/except:(IndexError, TypeError, ValueError)/return {lead}
Can't determine the bounds before executing the query, so skip
optimizations by falling back to a standard exact comparison.
