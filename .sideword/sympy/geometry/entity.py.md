---
style: plain
---

## <module> {doc}
The definition of the base geometrical entity with attributes common to
all derived geometrical entities.

Contains
========

GeometryEntity
GeometricSet

Notes
=====

A GeometryEntity is any object that has special geometric properties.
A GeometrySet is a superclass of any GeometryEntity that can also
be viewed as a sympy.sets.Set.  In particular, points are the only
GeometryEntity not considered a Set.

Rn is a GeometrySet representing n-dimensional Euclidean space. R2 and
R3 are currently the only ambient spaces implemented.



## ordering_of_classes {lead}
How entities are ordered; used by __cmp__ in GeometryEntity

## GeometryEntity {doc}
The base class for all geometrical entities.

    This class doesn't represent any particular geometric entity, it only
    provides the implementation of some methods common to all subclasses.

    

## GeometryEntity.__cmp__ {doc}
Comparison of two GeometryEntities.

## GeometryEntity.__contains__ {doc}
Subclasses should implement this method for anything more complex than equality.

## GeometryEntity.__getnewargs__ {doc}
Returns a tuple that will be passed to __new__ on unpickling.

## GeometryEntity.__ne__ {doc}
Test inequality of two geometrical entities.

## GeometryEntity.__new__.is_seq_and_not_point {lead}
Points are sequences, but they should not
be converted to Tuples, so use this detection function instead.

## GeometryEntity.__new__.is_seq_and_not_point#if:hasattr(a, 'is_Point') and a.is_Point {lead}
we cannot use isinstance(a, Point) since we cannot import Point

## GeometryEntity.__radd__ {doc}
Implementation of reverse add method.

## GeometryEntity.__rdiv__ {doc}
Implementation of reverse division method.

## GeometryEntity.__repr__ {doc}
String representation of a GeometryEntity that can be evaluated
        by sympy.

## GeometryEntity.__rmul__ {doc}
Implementation of reverse multiplication method.

## GeometryEntity.__rsub__ {doc}
Implementation of reverse substraction method.

## GeometryEntity.__str__ {doc}
String representation of a GeometryEntity.

## GeometryEntity._repr_svg_ {doc}
SVG representation of a GeometryEntity suitable for IPython

## GeometryEntity._repr_svg_#try~1/except:(NotImplementedError, TypeError)/return {lead}
if we have no SVG representation, return None so IPython
will fall back to the next representation

## GeometryEntity._repr_svg_#assign:xmin, ymin, xmax, ymax {lead}
Establish SVG canvas that will fit all the data + small space

## GeometryEntity._repr_svg_#if:xmin == xmax and ymin == ymax/assign:xmin, ymin, xmax, ymax {lead}
This is a point; buffer using an arbitrary size

## GeometryEntity._repr_svg_#if:xmin == xmax and ymin == ymax/else/assign:expand {lead}
Expand bounds by a fraction of the data ranges

## GeometryEntity._repr_svg_#if:xmin == xmax and ymin == ymax/else/assign:expand {trail}
or 10%; this keeps arrowheads in view (R plots use 4%)

## GeometryEntity._repr_svg_#try~2/except:(NotImplementedError, TypeError)/return {lead}
if we have no SVG representation, return None so IPython
will fall back to the next representation

## GeometryEntity._svg {doc}
Returns SVG path element for the GeometryEntity.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## GeometryEntity.ambient_dimension {doc}
What is the dimension of the space that the object is contained in?

## GeometryEntity.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## GeometryEntity.intersection {doc}

        Returns a list of all of the intersections of self with o.

        Notes
        =====

        An entity is not required to implement this method.

        If two different types of entities can intersect, the item with
        higher index in ordering_of_classes should implement
        intersections with anything having a lower index.

        See Also
        ========

        sympy.geometry.util.intersection

        

## GeometryEntity.is_similar {doc}
Is this geometrical entity similar to another geometrical entity?

        Two entities are similar if a uniform scaling (enlarging or
        shrinking) of one of the entities will allow one to obtain the other.

        Notes
        =====

        This method is not intended to be used directly but rather
        through the `are_similar` function found in util.py.
        An entity is not required to implement this method.
        If two different types of entities can be similar, it is only
        required that one of them be able to determine this.

        See Also
        ========

        scale

        

## GeometryEntity.reflect#if:l.slope == 0/if:not y {trail}
x-axis

## GeometryEntity.reflect#if:l.slope == 0/elif:l.slope == oo/if:not x {trail}
y-axis

## GeometryEntity.reflect#if:l.slope == 0/else/assign:d {trail}
y-intercept

## GeometryEntity.reflect#if:l.slope == 0/else/assign:x, y {lead}
apply the transform to a single point

## GeometryEntity.reflect#if:l.slope == 0/else/assign:reps {lead}
replace every point using that transform

## GeometryEntity.scale#return/arg:self {trail}
if this fails, override this class

## GeometrySet {doc}
Parent class of all GeometryEntity that are also Sets
    (compatible with sympy.sets)
    

## GeometrySet._contains {doc}
sympy.sets uses the _contains method, so include it for compatibility.

## GeometrySet._union {doc}
 Returns the union of self and o
        for use with sympy.sets.Set, if possible. 

## GeometrySet._union#if:o.is_FiniteSet {lead}
if its a FiniteSet, merge any points
we contain and return a union with the rest

## GeometrySet._intersect {doc}
 Returns a sympy.sets.Set of intersection objects,
        if possible. 

## GeometrySet._intersect#try/if:o.is_FiniteSet {lead}
if o is a FiniteSet, find the intersection directly
to avoid infinite recursion

## GeometrySet._intersect#try/except:NotImplementedError/return {lead}
sympy.sets.Set.reduce expects None if an object
doesn't know how to simplify

## GeometrySet._intersect#assign:points {lead}
put the points in a FiniteSet

## translate {doc}
Return the matrix to translate a 2-D point by x and y.

## scale {doc}
Return the matrix to multiply a 2-D point's coordinates by x and y.

    If pt is given, the scaling is done relative to that point.
