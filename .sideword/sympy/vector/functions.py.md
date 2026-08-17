---
style: plain
---

## express#if:isinstance(expr, Vector)/if:variables {lead}
Given expr is a Vector

## express#if:isinstance(expr, Vector)/if:variables/assign:system_list~1 {lead}
If variables attribute is True, substitute
the coordinate variables in the Vector

## express#if:isinstance(expr, Vector)/assign:outvec {lead}
Re-express in this coordinate system

## express#if:isinstance(expr, Vector)/else/if:variables/assign:system_set {lead}
Given expr is a scalar field

## express#if:isinstance(expr, Vector)/else/if:variables/for:x in expr.atoms(BaseScalar) {lead}
Substitute all the coordinate variables

## directional_derivative#if:len(coord_sys) > 0/assign:coord_sys {lead}
TODO: This gets a random coordinate system in case of multiple ones:

## is_conservative#if:not isinstance(field, Vector) {lead}
Field is conservative irrespective of system
Take the first coordinate system in the result of the
separate method of Vector

## is_solenoidal#if:not isinstance(field, Vector) {lead}
Field is solenoidal irrespective of system
Take the first coordinate system in the result of the
separate method in Vector

## scalar_potential#if:not is_conservative(field) {lead}
Check whether field is conservative

## scalar_potential#if:not isinstance(coord_sys, CoordSys3D) {lead}
Express the field exntirely in coord_sys
Substitute coordinate variables also

## scalar_potential#assign:temp_function {lead}
Calculate scalar potential function

## scalar_potential_difference#if:isinstance(field, Vector)/assign:scalar_fn {lead}
Get the scalar potential function

## scalar_potential_difference#if:isinstance(field, Vector)/else/assign:scalar_fn {lead}
Field is a scalar

## scalar_potential_difference#assign:origin {lead}
Express positions in required coordinate system

## scalar_potential_difference#assign:subs_dict1 {lead}
Get the two positions as substitution dicts for coordinate variables

## _path {doc}

    Calculates the 'path' of objects starting from 'from_object'
    to 'to_object', along with the index of the first common
    ancestor in the tree.

    Returns (index, list) tuple.
    

## orthogonalize#for:i, term in enumerate(vlist)/if:simplify(term).equals(Vector.zero) {lead}
TODO : The following line introduces a performance issue
and needs to be changed once a good solution for issue #10279 is
found.
