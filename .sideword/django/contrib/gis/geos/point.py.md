---
style: plain
---

## Point.__init__#if:x is None/elif:isinstance(x, (tuple, list))/assign:coords {lead}
Here a tuple or list was passed in under the `x` parameter.

## Point.__init__#if:x is None/elif:isinstance(x, six.integer_types + (float,)) and isinstance(y, six.integer_types + (float,))/if:isinstance(z, six.integer_types + (float,)) {lead}
Here X, Y, and (optionally) Z were passed in individually, as parameters.

## Point.__init__#call:super(Point, self).__init__ {lead}
Initializing using the address returned from the GEOS
 createPoint factory.

## Point._create_point {doc}

        Create a coordinate sequence, set X, Y, [Z], and create point
        

## Point._set_list#if:ptr/else/raise:GEOSException {lead}
can this happen?

## Point.__iter__ {doc}
Allows iteration over coordinates of this Point.

## Point.__len__ {doc}
Returns the number of dimensions for this Point (either 0, 2 or 3).

## Point.x~1 {doc}
Returns the X component of the Point.

## Point.x~2 {doc}
Sets the X component of the Point.

## Point.y~1 {doc}
Returns the Y component of the Point.

## Point.y~2 {doc}
Sets the Y component of the Point.

## Point.z~1 {doc}
Returns the Z component of the Point.

## Point.z~2 {doc}
Sets the Z component of the Point.

## Point.tuple~1#decorator:property {lead}
\### Tuple setting and retrieval routines. ###

## Point.tuple~1 {doc}
Returns a tuple of the point.

## Point.tuple~2 {doc}
Sets the coordinates of the point with the given tuple.

## Point.coords {lead}
The tuple and coords properties
