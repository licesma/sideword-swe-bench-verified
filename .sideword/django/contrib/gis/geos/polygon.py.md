---
style: plain
---

## Polygon.__init__#assign:ext_ring {lead}
Getting the ext_ring and init_holes parameters from the argument list

## Polygon.__init__#if:n_holes == 1 and isinstance(init_holes[0], (tuple, list)) {lead}
If initialized as Polygon(shell, (LinearRing, LinearRing)) [for backward-compatibility]

## Polygon.__iter__ {doc}
Iterates over each ring in the polygon.

## Polygon.__len__ {doc}
Returns the number of rings in this Polygon.

## Polygon.from_bbox {doc}
Constructs a Polygon from a bounding box (4-tuple).

## Polygon._create_polygon {lead}
\### These routines are needed for list-like operation w/ListMixin ###

## Polygon._create_polygon#if:not length {lead}
Instantiate LinearRing objects if necessary, but don't clone them yet
_construct_ring will throw a TypeError if a parameter isn't a valid ring
If we cloned the pointers here, we wouldn't be able to clean up
in case of error.

## Polygon._construct_ring {doc}
Helper routine for trying to construct a ring from the given parameter.

## Polygon._set_list#assign:prev_ptr {lead}
Getting the current pointer, replacing with the newly constructed
geometry, and destroying the old geometry.

## Polygon._get_single_internal {doc}

        Returns the ring at the specified index.  The first index, 0, will
        always return the exterior ring.  Indices > 0 will return the
        interior ring at the given index (e.g., poly[1] and poly[2] would
        return the first and second interior ring, respectively).

        CAREFUL: Internal/External are not the same as Interior/Exterior!
        _get_single_internal returns a pointer from the existing geometries for use
        internally by the object's methods.  _get_single_external returns a clone
        of the same geometry for use by external code.
        

## Polygon._get_single_internal#if:index == 0/else/return {lead}
Getting the interior ring, have to subtract 1 from the index.

## Polygon.num_interior_rings#decorator:property {lead}
\#### Polygon Properties ####

## Polygon.num_interior_rings {doc}
Returns the number of interior rings.

## Polygon.num_interior_rings#return {lead}
Getting the number of rings

## Polygon._get_ext_ring {doc}
Gets the exterior ring of the Polygon.

## Polygon._set_ext_ring {doc}
Sets the exterior ring of the Polygon.

## Polygon.exterior_ring {lead}
Properties for the exterior ring/shell.

## Polygon.tuple {doc}
Gets the tuple for each ring in this Polygon.

## Polygon.kml {doc}
Returns the KML representation of this Polygon.
