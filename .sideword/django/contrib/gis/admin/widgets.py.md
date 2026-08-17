---
style: plain
---

## geo_context {lead}
Creating a template context that contains Django settings
values needed by admin map templates.

## OpenLayersWidget {doc}

    Render an OpenLayers map using the WKT of the geometry.
    

## OpenLayersWidget.get_context#if:attrs {lead}
Update the template parameters with any attributes passed in.

## OpenLayersWidget.get_context#assign:self.params['wkt'] {lead}
Defaulting the WKT value to a blank string -- this
will be tested in the JavaScript and the appropriate
interface will be constructed.

## OpenLayersWidget.get_context#if:value and isinstance(value, str) {lead}
If a string reaches here (via a validation error on another
field) then just reconstruct the Geometry.

## OpenLayersWidget.get_context#assign:self.params['map_options'] {lead}
Constructing the dictionary of the map options.

## OpenLayersWidget.get_context#assign:self.params['name'] {lead}
Constructing the JavaScript module name using the name of
the GeometryField (passed in via the `attrs` keyword).
Use the 'name' attr for the field name (rather than 'field')

## OpenLayersWidget.get_context#assign:js_safe_name {lead}
note: we must switch out dashes for underscores since js
functions are created using the module variable

## OpenLayersWidget.get_context#if:value/assign:srid {lead}
Transforming the geometry to the projection used on the
OpenLayers map.

## OpenLayersWidget.get_context#if:value/assign:self.params['wkt'] {lead}
Setting the parameter WKT with that of the transformed
geometry.

## OpenLayersWidget.map_options {doc}
Build the map options hash for the OpenLayers template.

## OpenLayersWidget.map_options.ol_bounds {lead}
JavaScript construction utilities for the Bounds and Projection.

## OpenLayersWidget.map_options#assign:map_types {lead}
An array of the parameter name, the name of their OpenLayers
counterpart, and the type of variable they are.

## OpenLayersWidget.map_options#assign:map_options {lead}
Building the map options hash.
