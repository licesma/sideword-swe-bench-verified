---
style: plain
---

## BaseGeometryWidget {doc}

    The base class for rich geometry widgets.
    Render a map using the WKT of the geometry.
    

## BaseGeometryWidget.template_name {trail}
set on subclasses

## BaseGeometryWidget.get_context#if:value and isinstance(value, str) {lead}
If a string reaches here (via a validation error on another
field) then just reconstruct the Geometry.

## BaseGeometryWidget.get_context#if:value/if:value.srid and value.srid != self.map_srid {lead}
Check that srid of value and map match

## BaseGeometryWidget.get_context#call:context.update/arg:self.build_attrs(self.attrs, { 'name': name, 'module': 'geodjango_%s' % name.replace('-', '_'), 'serialized': self.serialize(value), 'geom_type': 'Geometry' if geom_type == 'Unknown' else geom_type, 'STATIC_URL': settings.STATIC_URL, 'LANGUAGE_BIDI': translation.get_language_bidi(), **(attrs or {}), })/arg:{ 'name': name, 'module': 'geodjango_%s' % name.replace('-', '_'), 'serialized': self.serialize(value), 'geom_type': 'Geometry' if geom_type == 'Unknown' else geom_type, 'STATIC_URL': settings.STATIC_URL, 'LANGUAGE_BIDI': translation.get_language_bidi(), **(attrs or {}), }/key:module {trail}
JS-safe

## OpenLayersWidget.deserialize#if:geom and json_regex.match(value) and self.map_srid != 4326 {lead}
GeoJSON assumes WGS84 (4326). Use the map's SRID instead.

## OSMWidget {doc}

    An OpenLayers/OpenStreetMap-based widget.
    
