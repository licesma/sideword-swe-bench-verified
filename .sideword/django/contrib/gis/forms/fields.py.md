---
style: plain
---

## GeometryField {doc}

    This is the basic form field for a Geometry.  Any textual input that is
    accepted by GEOSGeometry is accepted by this form.  By default,
    this includes WKT, HEXEWKB, WKB (in a buffer), and GeoJSON.
    

## GeometryField.srid {lead}
Pop out attributes from the database field, or use sensible
defaults (e.g., allow None).

## GeometryField.to_python {doc}

        Transforms the value to a Geometry object.
        

## GeometryField.to_python#if:not value.srid {lead}
Try to set the srid

## GeometryField.clean {doc}

        Validates that the input value can be converted to a Geometry
        object (which is returned).  A ValidationError is raised if
        the value cannot be instantiated as a Geometry.
        

## GeometryField.clean#if:str(geom.geom_type).upper() != self.geom_type and not self.geom_type == 'GEOMETRY' {lead}
Ensuring that the geometry is of the correct type (indicated
using the OGC string label).

## GeometryField.clean#if:self.srid and self.srid != -1 and self.srid != geom.srid {lead}
Transforming the geometry if the SRID was set.

## GeometryField.has_changed {doc}
 Compare geographic value of data with its initial value. 

## GeometryField.has_changed#if:initial and data {lead}
Only do a geographic comparison if both values are available

## GeometryField.has_changed#if:initial and data/return {lead}
If the initial value was not added by the browser, the geometry
provided may be slightly different, the first time it is saved.
The comparison is done with a very low tolerance.

## GeometryField.has_changed#if:initial and data/else/return {lead}
Check for change of state of existence
