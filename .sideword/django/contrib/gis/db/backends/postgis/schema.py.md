---
style: plain
---

## PostGISSchemaEditor._create_index_sql#if:field.geom_type == 'RASTER'/assign:field_column {lead}
For raster fields, wrap index creation SQL statement with ST_ConvexHull.
Indexes on raster columns are based on the convex hull of the raster.

## PostGISSchemaEditor._create_index_sql#if:field.geom_type == 'RASTER'/elif:field.dim > 2 and not field.geography/assign:field_column {lead}
Use "nd" ops which are fast on multidimensional cases

## PostGISSchemaEditor._alter_column_type_sql {doc}

        Special case when dimension changed.
        
