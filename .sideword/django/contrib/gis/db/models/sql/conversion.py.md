---
style: plain
---

## <module> {doc}

This module holds simple classes to convert geospatial values from the
database.


## AreaField {doc}
Wrapper for Area values.

## AreaField.from_db_value#if:isinstance(value, Decimal) {lead}
If the database returns a Decimal, convert it to a float as expected
by the Python geometric objects.

## AreaField.from_db_value#assign:area_att {lead}
If the units are known, convert value into area measure.

## DistanceField {doc}
Wrapper for Distance values.
