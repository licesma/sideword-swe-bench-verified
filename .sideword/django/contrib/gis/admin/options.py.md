---
style: plain
---

## spherical_mercator_srid {lead}
RemovedInDjango50Warning.

## GeoModelAdmin {lead}
RemovedInDjango50Warning.

## GeoModelAdmin {doc}

    The administration options class for Geographic models. Map settings
    may be overloaded from their defaults to create custom maps.
    

## GeoModelAdmin.default_lon {lead}
The default map settings that may be overloaded -- still subject
to API changes.

## GeoModelAdmin.media {doc}
Injects OpenLayers JavaScript into the admin.

## GeoModelAdmin.formfield_for_dbfield {doc}

        Overloaded from ModelAdmin so that an OpenLayersWidget is used
        for viewing/editing 2D GeometryFields (OpenLayers 2 does not support
        3D editing).
        

## GeoModelAdmin.formfield_for_dbfield#if:isinstance(db_field, models.GeometryField) and db_field.dim < 3/assign:kwargs['widget'] {lead}
Setting the widget with the newly defined widget.

## GeoModelAdmin.get_map_widget {doc}

        Return a subclass of the OpenLayersWidget (or whatever was specified
        in the `widget` attribute) using the settings from the attributes set
        in this class.
        

## GeoModelAdmin.get_map_widget.OLMap.params#key:units {trail}
likely should get from object

## OSMGeoAdmin {lead}
RemovedInDjango50Warning.
