---
style: plain
---

## <module> {doc}

 This module houses the GEOSCoordSeq object, which is used internally
 by GEOSGeometry to house the actual coordinates of the Point,
 LineString, and LinearRing geometries.


## GEOSCoordSeq {doc}
The internal representation of a list of coordinates inside a Geometry.

## GEOSCoordSeq.__init__ {doc}
Initializes from a GEOS pointer.

## GEOSCoordSeq.__iter__ {doc}
Iterates over each point in the coordinate sequence.

## GEOSCoordSeq.__len__ {doc}
Returns the number of points in the coordinate sequence.

## GEOSCoordSeq.__str__ {doc}
Returns the string representation of the coordinate sequence.

## GEOSCoordSeq.__getitem__ {doc}
Returns the coordinate sequence value at the given index.

## GEOSCoordSeq.__setitem__ {doc}
Sets the coordinate sequence value at the given index.

## GEOSCoordSeq.__setitem__#if:isinstance(value, (list, tuple)) {lead}
Checking the input value

## GEOSCoordSeq.__setitem__#if:self.dims == 3 and self._z {lead}
Checking the dims of the input

## GEOSCoordSeq.__setitem__#call:self.setX {lead}
Setting the X, Y, Z

## GEOSCoordSeq._checkindex {lead}
\#### Internal Routines ####

## GEOSCoordSeq._checkindex {doc}
Checks the given index.

## GEOSCoordSeq._checkdim {doc}
Checks the given dimension.

## GEOSCoordSeq.getOrdinate {lead}
\#### Ordinate getting and setting routines ####

## GEOSCoordSeq.getOrdinate {doc}
Returns the value for the given dimension and index.

## GEOSCoordSeq.setOrdinate {doc}
Sets the value for the given dimension and index.

## GEOSCoordSeq.getX {doc}
Get the X value at the index.

## GEOSCoordSeq.setX {doc}
Set X with the value at the given index.

## GEOSCoordSeq.getY {doc}
Get the Y value at the given index.

## GEOSCoordSeq.setY {doc}
Set Y with the value at the given index.

## GEOSCoordSeq.getZ {doc}
Get Z with the value at the given index.

## GEOSCoordSeq.setZ {doc}
Set Z with the value at the given index.

## GEOSCoordSeq.size#decorator:property {lead}
\### Dimensions ###

## GEOSCoordSeq.size {doc}
Returns the size of this coordinate sequence.

## GEOSCoordSeq.dims {doc}
Returns the dimensions of this coordinate sequence.

## GEOSCoordSeq.hasz {doc}

        Returns whether this coordinate sequence is 3D.  This property value is
        inherited from the parent Geometry.
        

## GEOSCoordSeq.clone {lead}
\### Other Methods ###

## GEOSCoordSeq.clone {doc}
Clones this coordinate sequence.

## GEOSCoordSeq.kml {doc}
Returns the KML representation for the coordinates.

## GEOSCoordSeq.kml#if:self.hasz {lead}
Getting the substitution string depending on whether the coordinates have
 a Z dimension.

## GEOSCoordSeq.tuple {doc}
Returns a tuple version of this coordinate sequence.
