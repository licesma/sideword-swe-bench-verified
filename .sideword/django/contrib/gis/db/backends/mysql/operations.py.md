---
style: plain
---

## MySQLOperations.gis_operators#return/key:bbcontains/arg:func {trail}
For consistency w/PostGIS API

## MySQLOperations.gis_operators#return/key:bboverlaps/arg:func {trail}
...

## MySQLOperations.gis_operators#return/key:contained/arg:func {trail}
...

## MySQLOperations.get_geom_placeholder {doc}

        The placeholder here has to include MySQL's WKT constructor.  Because
        MySQL does not support spatial transformations, there is no need to
        modify the placeholder based on the contents of the given value.
        

## MySQLOperations.convert_invalid_empty_geometry_collection {lead}
https://dev.mysql.com/doc/refman/en/spatial-function-argument-handling.html
MySQL 5.7.5 adds support for the empty geometry collections, but they are represented with invalid WKT.
