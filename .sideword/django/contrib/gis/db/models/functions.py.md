---
style: plain
---

## GeoFunc.resolve_expression#for:pos, expr in enumerate(res.source_expressions[1:], start=1)/if:isinstance(expr, GeomValue) and expr.srid != base_srid/assign:res.source_expressions[pos] {lead}
Automatic SRID conversion so objects are comparable

## SQLiteDecimalToFloatMixin {doc}

    By default, Decimal values are converted to str by the SQLite backend, which
    is not acceptable by the GIS functions expecting numeric values.
    

## Area.as_sql#if:connection.ops.geography/else/assign:source_fields {lead}
Getting the area units of the geographic field.

## Area.as_sql#if:connection.ops.geography/else/if:len(source_fields)/if:source_field.geodetic(connection)/raise:NotImplementedError {lead}
TODO: Do we want to support raw number areas for geodetic fields?

## Area.output_field#arg:'sq_m' {trail}
Oracle returns area in units of meters.

## AsKML.as_sqlite#call:self.source_expressions.pop {lead}
No version parameter

## DistanceResultMixin.convert_value#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## Distance.as_postgresql#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## Distance.as_postgresql#if:self.source_is_geography()/for:pos, expr in enumerate( self.source_expressions[self.geom_param_pos + 1:], start=self.geom_param_pos + 1) {lead}
Set parameters as geography if base field is geography

## Distance.as_postgresql#if:self.source_is_geography()/elif:geo_field.geodetic(connection)/if:self.spheroid {lead}
Geometry fields with geodetic (lon/lat) coordinates need special distance functions

## Distance.function {trail}
More accurate, resource intensive

## Distance.as_postgresql#if:self.source_is_geography()/elif:geo_field.geodetic(connection)/if:self.spheroid/assign:self.source_expressions[2] {lead}
Replace boolean param by the real spheroid of the base field

## Length.as_sql#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## Length.as_postgresql#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## Length.function {lead}
Geometry fields with geodetic (lon/lat) coordinates need length_spheroid

## Perimeter.as_postgresql#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## Perimeter.as_sqlite#assign:geo_field/arg:srid {trail}
Fake field to get SRID info

## SnapToGrid.__init__#if:nargs in (1, 2)/elif:nargs == 4/call:expressions.extend~1 {lead}
Reverse origin and size param ordering

## Transform.srid#return {lead}
Make srid the resulting srid of the transformation

## Transform.convert_value#if:not connection.ops.postgis and not value.srid/assign:value.srid {lead}
Some backends do not set the srid on the returning geometry

## Translate.as_sqlite#if:len(self.source_expressions) < 4/call:self.source_expressions.append {lead}
Always provide the z parameter for ST_Translate
