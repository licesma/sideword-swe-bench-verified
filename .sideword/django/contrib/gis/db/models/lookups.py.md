---
style: plain
---

## GISLookup._check_geo_field {doc}

        Utility for checking the given lookup with the given model options.
        The lookup is a string either specifying the geographic field, e.g.
        'point, 'the_geom', or a related lookup on a geographic field like
        'address__point'.

        If a BaseSpatialField exists according to the given lookup on the model
        options, it will be returned. Otherwise return None.
        

## GISLookup._check_geo_field#assign:field_list {lead}
This takes into account the situation where the lookup is a
lookup to a related geographic field, e.g., 'address__point'.

## GISLookup._check_geo_field#call:field_list.reverse {lead}
Reversing so list operates like a queue of related lookups,
and popping the top lookup.

## GISLookup._check_geo_field#try/while:len(field_list) {lead}
If the field list is still around, then it means that the
lookup was for a geometry field across a relationship --
thus we keep on getting the related model options and the
model field associated with the next field in the list
until there's no more left.

## GISLookup._check_geo_field#if:isinstance(geo_fld, BaseSpatialField) {lead}
Finally, make sure we got a Geographic field and return.

## GISLookup.process_band_indices {doc}

        Extract the lhs band index from the band transform class and the rhs
        band index from the input tuple.
        

## GISLookup.process_band_indices#if:only_lhs {lead}
PostGIS band indices are 1-based, so the band index needs to be
increased to be consistent with the GDALRaster band indices.

## GISLookup.get_db_prep_lookup#if:isinstance(value, (tuple, list)) {lead}
get_db_prep_lookup is called by process_rhs from super class

## GISLookup.get_db_prep_lookup#if:isinstance(value, (tuple, list))/assign:params {lead}
First param is assumed to be the geometric object

## GISLookup.process_rhs#if:isinstance(self.rhs, Query)/return {lead}
If rhs is some Query, don't touch it.

## GISLookup.process_rhs#if:isinstance(self.rhs, Col)/assign:geo_fld {lead}
Make sure the F Expression destination field exists, and
set an `srid` attribute with the same as that of the
destination.

## GISLookup.process_rhs#if:isinstance(self.rhs, Col)/elif:isinstance(self.rhs, (list, tuple))/if:(len(self.rhs) == 2 and not self.lookup_name == 'relate') or (len(self.rhs) == 3 and self.lookup_name == 'relate') {lead}
Check if a band index was passed in the query argument.

## GISLookup.get_rhs_op#return {lead}
Unlike BuiltinLookup, the GIS get_rhs_op() implementation should return
an object (SpatialOperator) with an as_sql() method to allow for more
complex computations (where the lhs part can be mixed in).

## OverlapsLeftLookup {lead}
------------------
Geometry operators
------------------

## OverlapsLeftLookup {doc}

    The overlaps_left operator returns true if A's bounding box overlaps or is to the
    left of B's bounding box.
    

## OverlapsRightLookup {doc}

    The 'overlaps_right' operator returns true if A's bounding box overlaps or is to the
    right of B's bounding box.
    

## OverlapsBelowLookup {doc}

    The 'overlaps_below' operator returns true if A's bounding box overlaps or is below
    B's bounding box.
    

## OverlapsAboveLookup {doc}

    The 'overlaps_above' operator returns true if A's bounding box overlaps or is above
    B's bounding box.
    

## LeftLookup {doc}

    The 'left' operator returns true if A's bounding box is strictly to the left
    of B's bounding box.
    

## RightLookup {doc}

    The 'right' operator returns true if A's bounding box is strictly to the right
    of B's bounding box.
    

## StrictlyBelowLookup {doc}

    The 'strictly_below' operator returns true if A's bounding box is strictly below B's
    bounding box.
    

## StrictlyAboveLookup {doc}

    The 'strictly_above' operator returns true if A's bounding box is strictly above B's
    bounding box.
    

## SameAsLookup {doc}

    The "~=" operator is the "same as" operator. It tests actual geometric
    equality of two features. So if A and B are the same feature,
    vertex-by-vertex, the operator returns true.
    

## ExactLookup.lookup_name {lead}
Alias of same_as

## BBContainsLookup {doc}

    The 'bbcontains' operator returns true if A's bounding box completely contains
    by B's bounding box.
    

## BBOverlapsLookup {doc}

    The 'bboverlaps' operator returns true if A's bounding box overlaps B's bounding box.
    

## ContainedLookup {doc}

    The 'contained' operator returns true if A's bounding box is completely contained
    by B's bounding box.
    

## ContainsLookup {lead}
------------------
Geometry functions
------------------

## RelateLookup.get_db_prep_lookup#assign:backend_op {lead}
Check the pattern argument

## DistanceLookupBase.process_rhs#if:len(self.rhs) > 2 and not self.rhs[2] == 'spheroid' {lead}
Check if the second parameter is a band index.

## DistanceLookupBase.process_rhs#assign:dist_param {lead}
Getting the distance parameter in the units of the field.
