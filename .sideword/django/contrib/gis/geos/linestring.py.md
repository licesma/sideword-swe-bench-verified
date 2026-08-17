---
style: plain
---

## LineString.__init__ {doc}

        Initializes on the given sequence -- may take lists, tuples, NumPy arrays
        of X,Y pairs, or Point objects.  If Point objects are used, ownership is
        _not_ transferred to the LineString object.

        Examples:
         ls = LineString((1, 1), (2, 2))
         ls = LineString([(1, 1), (2, 2)])
         ls = LineString(array([(1, 1), (2, 2)]))
         ls = LineString(Point(1, 1), Point(2, 2))
        

## LineString.__init__#if:len(args) == 1 {lead}
If only one argument provided, set the coords array appropriately

## LineString.__init__#assign:srid {lead}
If SRID was passed in with the keyword arguments

## LineString.__init__#if:isinstance(coords, (tuple, list))/assign:ndim {lead}
Getting the number of coords and the number of dimensions -- which
 must stay the same, e.g., no LineString((1, 2), (1, 2, 3)).

## LineString.__init__#if:isinstance(coords, (tuple, list))/for:coord in coords {lead}
Incrementing through each of the coordinates and verifying

## LineString.__init__#if:isinstance(coords, (tuple, list))/else/assign:shape {trail}
Using numpy's shape.

## LineString.__init__#assign:cs {lead}
Creating a coordinate sequence object because it is easier to
set the points using GEOSCoordSeq.__setitem__().

## LineString.__init__#call:super(LineString, self).__init__ {lead}
Calling the base geometry initialization with the returned pointer
 from the function.

## LineString.__iter__ {doc}
Allows iteration over this LineString.

## LineString.__len__ {doc}
Returns the number of points in this LineString.

## LineString._set_list#assign:hasz {trail}
I don't understand why these are different

## LineString._set_list#assign:cs {lead}
create a new coordinate sequence and populate accordingly

## LineString._set_list#if:ptr/else/raise:GEOSException {lead}
can this happen?

## LineString.tuple#decorator:property {lead}
\#### Sequence Properties ####

## LineString.tuple {doc}
Returns a tuple version of the geometry from the coordinate sequence.

## LineString._listarr {doc}

        Internal routine that returns a sequence (list) corresponding with
        the given function.  Will return a numpy array if possible.
        

## LineString._listarr#if:numpy/return/arg:lst {trail}
ARRRR!

## LineString.array {doc}
Returns a numpy array for the LineString.

## LineString.x {doc}
Returns a list or numpy array of the X variable.

## LineString.y {doc}
Returns a list or numpy array of the Y variable.

## LineString.z {doc}
Returns a list or numpy array of the Z variable.

## LinearRing {lead}
LinearRings are LineStrings used within Polygons.
