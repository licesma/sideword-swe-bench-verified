---
style: plain
---

## add_srs_entry#if:not isinstance(srs, SpatialReference) {lead}
If argument is not a `SpatialReference` instance, use it as parameter
to construct a `SpatialReference` instance.

## add_srs_entry#assign:kwargs {lead}
Initializing the keyword arguments dictionary for both PostGIS
and SpatiaLite.

## add_srs_entry#assign:srs_field_names {lead}
Backend-specific fields for the SpatialRefSys model.

## add_srs_entry#if:'ref_sys_name' in srs_field_names/assign:kwargs['ref_sys_name'] {lead}
SpatiaLite specific

## add_srs_entry#try {lead}
Creating the spatial_ref_sys model.

## add_srs_entry#try/call:SpatialRefSys.objects.using(database).get {lead}
Try getting via SRID only, because using all kwargs may
differ from exact wkt/proj in database.
