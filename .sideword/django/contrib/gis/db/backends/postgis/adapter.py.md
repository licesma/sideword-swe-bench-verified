---
style: plain
---

## <module> {doc}

 This object provides quoting for GEOS geometries into PostgreSQL/PostGIS.


## PostGISAdapter.__init__ {doc}

        Initialize on the spatial object.
        

## PostGISAdapter.__init__#if:self.is_geometry {lead}
Getting the WKB (in string form, to allow easy pickling of
the adaptor) and the SRID from the geometry or raster.

## PostGISAdapter.__conform__#if:proto == ISQLQuote {lead}
Does the given protocol conform to what Psycopg2 expects?

## PostGISAdapter.prepare {doc}

        This method allows escaping the binary in the style required by the
        server's `standard_conforming_string` setting.
        

## PostGISAdapter.getquoted {doc}

        Return a properly quoted string for use in PostgreSQL/PostGIS.
        

## PostGISAdapter.getquoted#if:self.is_geometry/return {lead}
Psycopg will figure out whether to use E'\\000' or '\000'.

## PostGISAdapter.getquoted#if:self.is_geometry/else/return {lead}
For rasters, add explicit type cast to WKB string.
