---
style: plain
---

## GISLookup.process_rhs_params#if:self.rhs_params/if:len(self.rhs_params) == (2 if self.lookup_name == 'relate' else 1) {lead}
Check if a band index was passed in the query argument.

## GISLookup.process_band_indices {doc}

        Extract the lhs band index from the band transform class and the rhs
        band index from the input tuple.
        

## GISLookup.process_band_indices#if:only_lhs {lead}
PostGIS band indices are 1-based, so the band index needs to be
increased to be consistent with the GDALRaster band indices.

## GISLookup.get_db_prep_lookup#return {lead}
get_db_prep_lookup is called by process_rhs from super class

## GISLookup.process_rhs#if:isinstance(self.rhs, Query)/return {lead}
If rhs is some Query, don't touch it.

## GISLookup.get_rhs_op#return {lead}
Unlike BuiltinLookup, the GIS get_rhs_op() implementation should return
an object (SpatialOperator) with an as_sql() method to allow for more
complex computations (where the lhs part can be mixed in).

## OverlapsLeftLookup#decorator:BaseSpatialField.register_lookup {lead}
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
    

## BBContainsLookup {doc}

    The 'bbcontains' operator returns true if A's bounding box completely contains
    by B's bounding box.
    

## BBOverlapsLookup {doc}

    The 'bboverlaps' operator returns true if A's bounding box overlaps B's bounding box.
    

## ContainedLookup {doc}

    The 'contained' operator returns true if A's bounding box is completely contained
    by B's bounding box.
    

## ContainsLookup#decorator:BaseSpatialField.register_lookup {lead}
------------------
Geometry functions
------------------

## RelateLookup.process_rhs#assign:pattern {lead}
Check the pattern argument

## DistanceLookupBase.process_rhs_params#if:len(self.rhs_params) > 1 and self.rhs_params[1] != 'spheroid' {lead}
Check if the second parameter is a band index.
