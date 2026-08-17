---
style: plain
---

## <module> {doc}

The SpatialProxy object allows for lazy-geometries and lazy-rasters. The proxy
uses Python descriptors for instantiating and setting Geometry or Raster
objects corresponding to geographic model fields.

Thanks to Robert Coup for providing this functionality (see #4322).


## SpatialProxy.__init__ {doc}

        Proxy initializes on the given Geometry or Raster class (not an instance)
        and the corresponding field.
        

## SpatialProxy.__get__ {doc}

        This accessor retrieves the geometry or raster, initializing it using
        the corresponding class specified during initialization and the value
        of the field. Currently, GEOS or OGR geometries as well as GDALRasters
        are supported.
        

## SpatialProxy.__get__#if:instance is None/return {lead}
Accessed on a class, not an instance

## SpatialProxy.__get__#try {lead}
Getting the value of the field.

## SpatialProxy.__get__#if:isinstance(geo_value, self._klass)/else/assign:geo_obj {lead}
Otherwise, a geometry or raster object is built using the field's
contents, and the model's corresponding attribute is set.

## SpatialProxy.__set__ {doc}

        This accessor sets the proxied geometry or raster with the
        corresponding class specified during initialization.

        To set geometries, values of None, HEXEWKB, or WKT may be used.
        To set rasters, JSON or dict values may be used.
        

## SpatialProxy.__set__#assign:gtype {lead}
The geographic type of the field.

## SpatialProxy.__set__#if:gtype == 'RASTER' and (value is None or isinstance(value, six.string_types + (dict, self._klass)))/pass {lead}
For raster fields, assure input is None or a string, dict, or
raster instance.

## SpatialProxy.__set__#if:gtype == 'RASTER' and (value is None or isinstance(value, six.string_types + (dict, self._klass)))/elif:isinstance(value, self._klass) and (str(value.geom_type).upper() == gtype or gtype == 'GEOMETRY')/if:value.srid is None {lead}
The geometry type must match that of the field -- unless the
general GeometryField is used.

## SpatialProxy.__set__#if:gtype == 'RASTER' and (value is None or isinstance(value, six.string_types + (dict, self._klass)))/elif:isinstance(value, self._klass) and (str(value.geom_type).upper() == gtype or gtype == 'GEOMETRY')/if:value.srid is None/assign:value.srid {lead}
Assigning the field SRID if the geometry has no SRID.

## SpatialProxy.__set__#if:gtype == 'RASTER' and (value is None or isinstance(value, six.string_types + (dict, self._klass)))/elif:value is None or isinstance(value, six.string_types + (six.memoryview,))/pass {lead}
Set geometries with None, WKT, HEX, or WKB

## SpatialProxy.__set__#assign:instance.__dict__[self._field.attname] {lead}
Setting the objects dictionary with the value, and returning.
