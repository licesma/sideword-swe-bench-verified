---
style: plain
---

## OGRGeomType {doc}
Encapsulate OGR Geometry Types.

## OGRGeomType._types {lead}
Dictionary of acceptable OGRwkbGeometryType s and their string names.

## OGRGeomType._str_types {lead}
Reverse type dictionary, keyed by lowercase of the name.

## OGRGeomType.__init__ {doc}
Figure out the correct OGR Type based upon the input.

## OGRGeomType.num {lead}
Setting the OGR geometry type number.

## OGRGeomType.__str__ {doc}
Return the value of the name property.

## OGRGeomType.__eq__ {doc}

        Do an equivalence test on the OGR type with the given
        other OGRGeomType, the short-hand string, or the integer.
        

## OGRGeomType.name {doc}
Return a short-hand string form of the OGR Geometry type.

## OGRGeomType.django {doc}
Return the Django GeometryField for this OGR Type.

## OGRGeomType.to_multi {doc}

        Transform Point, LineString, Polygon, and their 25D equivalents
        to their Multi... counterpart.
        
