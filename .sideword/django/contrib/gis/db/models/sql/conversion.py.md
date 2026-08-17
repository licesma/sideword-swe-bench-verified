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

## AreaField.from_db_value#if:value is not None and self.area_att {lead}
If the units are known, convert value into area measure.

## DistanceField {doc}
Wrapper for Distance values.

## GeomField {doc}

    Wrapper for Geometry values.  It is a lightweight alternative to
    using GeometryField (which requires an SQL query upon instantiation).
    

## GeomField.geom_type {lead}
Hacky marker for get_db_converters()

## GMLField {doc}

    Wrapper for GML to be used by Oracle to ensure Database.LOB conversion.
    
