---
style: plain
---

## GeoFuncMixin.__init__#for:pos in self.geom_param_pos {lead}
Ensure that value expressions are geometric.

## GeoFuncMixin.resolve_expression#assign:source_fields {lead}
Ensure that expressions are geometric.

## GeoFuncMixin.resolve_expression#for:pos in self.geom_param_pos[1:]/if:expr_srid != base_srid/assign:res.source_expressions[pos] {lead}
Automatic SRID conversion so objects are comparable.

## SQLiteDecimalToFloatMixin {doc}

    By default, Decimal values are converted to str by the SQLite backend, which
    is not acceptable by the GIS functions expecting numeric values.
    

## Distance.as_postgresql#if:not geography and self.geo_field.geodetic(connection)/if:self.spheroid {lead}
Geometry fields with geodetic (lon/lat) coordinates need special distance functions

## Distance.as_postgresql#if:not geography and self.geo_field.geodetic(connection)/if:self.spheroid/assign:function {lead}
DistanceSpheroid is more accurate and resource intensive than DistanceSphere

## Distance.as_postgresql#if:not geography and self.geo_field.geodetic(connection)/if:self.spheroid/call:clone.source_expressions.append {lead}
Replace boolean param by the real spheroid of the base field

## Distance.as_sqlite#if:self.geo_field.geodetic(connection)/assign:extra_context['template'] {lead}
SpatiaLite returns NULL instead of zero on geodetic coordinates

## GeoHash.as_mysql#if:len(clone.source_expressions) < 2 {lead}
If no precision is provided, set it to the maximum.

## Length.as_postgresql#if:self.source_is_geography()/elif:self.geo_field.geodetic(connection)/assign:function {lead}
Geometry fields with geodetic (lon/lat) coordinates need length_spheroid

## SnapToGrid.__init__#if:nargs in (1, 2)/elif:nargs == 4/assign:expressions {lead}
Reverse origin and size param ordering

## Translate.as_sqlite#if:len(self.source_expressions) < 4/call:clone.source_expressions.append {lead}
Always provide the z parameter for ST_Translate
