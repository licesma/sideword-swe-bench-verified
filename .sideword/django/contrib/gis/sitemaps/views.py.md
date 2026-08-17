---
style: plain
---

## kml {doc}

    This view generates KML for the given app label, model, and field name.

    The field name must be that of a geographic field.
    

## kml#if:connection.features.has_AsKML_function/assign:placemarks {lead}
Database will take care of transformation.

## kml#if:connection.features.has_AsKML_function/else/assign:placemarks {lead}
If the database offers no KML method, we use the `kml`
attribute of the lazy geometry instead.

## kml#if:compress {lead}
Getting the render function and rendering to the correct.

## kmz {doc}

    This view returns KMZ for the given app label, model, and field name.
    
