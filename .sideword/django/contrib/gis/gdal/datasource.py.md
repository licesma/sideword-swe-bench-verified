---
style: plain
---

## <module> {doc}

 DataSource is a wrapper for the OGR Data Source object, which provides
 an interface for reading vector geometry data from many different file
 formats (including ESRI shapefiles).

 When instantiating a DataSource object, use the filename of a
 GDAL-supported data source.  For example, a SHP file or a
 TIGER/Line file from the government.

 The ds_driver keyword is used internally when a ctypes pointer
 is passed in directly.

 Example:
  ds = DataSource('/home/foo/bar.shp')
  for layer in ds:
      for feature in layer:
          # Getting the geometry for the feature.
          g = feature.geom

          # Getting the 'description' field for the feature.
          desc = feature['description']

          # We can also increment through all of the fields
          #  attached to this feature.
          for field in feature:
              # Get the name of the field (e.g. 'description')
              nm = field.name

              # Get the type (integer) of the field, e.g. 0 => OFTInteger
              t = field.type

              # Returns the value the field; OFTIntegers return ints,
              #  OFTReal returns floats, all else returns string.
              val = field.value


## DataSource {lead}
For more information, see the OGR C API documentation:
 https://gdal.org/api/vector_c_api.html

The OGR_DS_* routines are relevant here.

## DataSource {doc}
Wraps an OGR Data Source object.

## DataSource.__init__#if:write {lead}
The write flag.

## DataSource.encoding {lead}
See also https://trac.osgeo.org/gdal/wiki/rfc23_ogr_unicode

## DataSource.__init__#if:isinstance(ds_input, (str, Path))/assign:ds_driver {lead}
The data source driver is a void pointer.

## DataSource.__init__#if:isinstance(ds_input, (str, Path))/try/assign:ds {lead}
OGROpen will auto-detect the data source type.

## DataSource.__init__#if:isinstance(ds_input, (str, Path))/try/except:GDALException/raise:GDALException {lead}
Making the error message more clear rather than something
like "Invalid pointer returned from OGROpen".

## DataSource.__init__#if:ds/else/raise:GDALException {lead}
Raise an exception if the returned pointer is NULL

## DataSource.__getitem__ {doc}
Allows use of the index [] operator to get a layer at the index.

## DataSource.__len__ {doc}
Return the number of layers within the data source.

## DataSource.__str__ {doc}
Return OGR GetName and Driver for the Data Source.

## DataSource.layer_count {doc}
Return the number of layers in the data source.

## DataSource.name {doc}
Return the name of the data source.
