---
style: plain
---

## ArrayField.__init__#if:hasattr(self.base_field, 'from_db_value') {lead}
For performance, only add a from_db_value() method if the base field
implements it.

## ArrayField.check#if:self.base_field.remote_field/else/assign:base_errors {lead}
Remove the field name checks as they are not needed here.

## ArrayField.to_python#if:isinstance(value, six.string_types)/assign:vals {lead}
Assume we're deserializing

## ArrayField.get_transform#if:'_' not in name/try/else/assign:index {trail}
postgres uses 1-indexing

## ArrayField.get_transform#try/assign:end/arg:end {trail}
don't add one here because postgres slices are weird

## ArrayLenTransform.as_sql#return {lead}
Distinguish NULL and empty arrays

## ArrayInLookup.get_prep_lookup#assign:prepared_values {lead}
In.process_rhs() expects values to be hashable, so convert lists
to tuples.
