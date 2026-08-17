---
style: plain
---

## OGRGeomType {doc}
Encapsulates OGR Geometry Types.

## OGRGeomType._types {lead}
Dictionary of acceptable OGRwkbGeometryType s and their string names.

## OGRGeomType._str_types {lead}
Reverse type dictionary, keyed by lower-case of the name.

## OGRGeomType.__init__ {doc}
Figures out the correct OGR Type based upon the input.

## OGRGeomType.num {lead}
Setting the OGR geometry type number.

## OGRGeomType.__str__ {doc}
Returns the value of the name property.

## OGRGeomType.__eq__ {doc}

        Does an equivalence test on the OGR type with the given
        other OGRGeomType, the short-hand string, or the integer.
        

## OGRGeomType.name {doc}
Returns a short-hand string form of the OGR Geometry type.

## OGRGeomType.django {doc}
Returns the Django GeometryField for this OGR Type.

## OGRGeomType.to_multi {doc}

        Transform Point, LineString, Polygon, and their 25D equivalents
        to their Multi... counterpart.
        
