---
style: plain
---

## Point {doc}

    Represents a point in 3-D space.
    

## Point.__new__#if:not isinstance(position, Vector) {lead}
Check the args first

## Point.__new__#if:parent_point is None~1 {lead}
Super class construction

## Point.__new__#assign:obj._name {lead}
Decide the object parameters

## Point.__new__#return {lead}
Return object

## Point.position_wrt#if:other == self {lead}
Handle special cases

## Point.position_wrt#assign:rootindex, path {lead}
Else, use point tree to calculate position

## Point.express_coordinates#assign:pos_vect {lead}
Determine the position vector

## Point.express_coordinates#return {lead}
Express it in the given coordinate system
