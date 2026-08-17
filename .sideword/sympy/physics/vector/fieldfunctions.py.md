---
style: plain
---

## curl#assign:vectx {lead}
A mechanical approach to avoid looping overheads

## is_conservative#if:field == Vector(0) {lead}
Field is conservative irrespective of frame
Take the first frame in the result of the
separate method of Vector

## is_solenoidal#if:field == Vector(0) {lead}
Field is solenoidal irrespective of frame
Take the first frame in the result of the
separate method in Vector

## scalar_potential#if:not is_conservative(field) {lead}
Check whether field is conservative

## scalar_potential#call:_check_frame {lead}
Express the field exntirely in frame
Substitute coordinate variables also

## scalar_potential#assign:dimensions {lead}
Make a list of dimensions of the frame

## scalar_potential#assign:temp_function {lead}
Calculate scalar potential function

## scalar_potential_difference#if:isinstance(field, Vector)/assign:scalar_fn {lead}
Get the scalar potential function

## scalar_potential_difference#if:isinstance(field, Vector)/else/assign:scalar_fn {lead}
Field is a scalar

## scalar_potential_difference#assign:position1 {lead}
Express positions in required frame

## scalar_potential_difference#assign:subs_dict1 {lead}
Get the two positions as substitution dicts for coordinate variables
