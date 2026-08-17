---
style: plain
---

## RangeBoundary {doc}
A class that represents range boundaries.

## RangeOperators.EQUAL {lead}
https://www.postgresql.org/docs/current/functions-range.html#RANGE-OPERATORS-TABLE

## RangeField.__init__#if:hasattr(self, 'base_field') {lead}
Initializing base_field here ensures that its model matches the model for self.

## RangeField.to_python#if:isinstance(value, str)/assign:vals {lead}
Assume we're deserializing

## DateTimeRangeContains {doc}

    Lookup for Date/DateTimeRange containment to cast the rhs to the correct
    type.
    

## DateTimeRangeContains.process_rhs#if:isinstance(self.rhs, datetime.date) {lead}
Transform rhs value for db lookup.

## DateTimeRangeContains.as_postgresql#assign:cast_sql {lead}
Cast the rhs if needed.

## DateTimeRangeContains.as_postgresql#if:isinstance(self.rhs, models.Expression) and self.rhs._output_field_or_none and not isinstance(self.rhs._output_field_or_none, self.lhs.output_field.__class__)/assign:cast_internal_type {lead}
Skip cast if rhs has a matching range type.

## RangeContainedBy.process_rhs#assign:db_type {lead}
Ignore precision for DecimalFields.
