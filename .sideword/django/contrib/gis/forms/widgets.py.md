---
style: plain
---

## BaseGeometryWidget {doc}

    The base class for rich geometry widgets.
    Renders a map using the WKT of the geometry.
    

## BaseGeometryWidget.template_name {trail}
set on subclasses

## BaseGeometryWidget.render#if:value and isinstance(value, six.string_types) {lead}
If a string reaches here (via a validation error on another
field) then just reconstruct the Geometry.

## BaseGeometryWidget.render#if:value/if:value.srid != self.map_srid {lead}
Check that srid of value and map match

## BaseGeometryWidget.render#assign:context/arg:module {trail}
JS-safe

## OSMWidget {doc}

    An OpenLayers/OpenStreetMap-based widget.
    
