---
style: plain
---

## express#if:isinstance(expr, Vector)/if:variables {lead}
Given expr is a Vector

## express#if:isinstance(expr, Vector)/if:variables/assign:frame_list {lead}
If variables attribute is True, substitute
the coordinate variables in the Vector

## express#if:isinstance(expr, Vector)/assign:outvec {lead}
Re-express in this frame

## express#if:isinstance(expr, Dyadic)/else/if:variables/assign:frame_set {lead}
Given expr is a scalar field

## express#if:isinstance(expr, Dyadic)/else/if:variables/for:x in expr.free_symbols {lead}
Subsitute all the coordinate variables

## kinematic_equations#assign:approved_orders {lead}
Code below is checking and sanitizing input

## kinematic_equations#assign:rot_order~1/arg:rot_order {trail}
Now we need to make sure XYZ = 123

## kinematic_equations#if:rot_type.lower() in ['body', 'space']/assign:q1, q2, q3 {lead}
Actual hard-coded kinematic differential equations

## kinematic_equations#if:rot_type.lower() in ['body', 'space']/elif:rot_type.lower() == 'quaternion'/assign:e0, e1, e2, e3 {lead}
Actual hard-coded kinematic differential equations

## get_motion_params._process_vector_differential {lead}
\#Helper functions

## get_motion_params._process_vector_differential {doc}

        Helper function for get_motion methods. Finds derivative of vectdiff wrt
        variable, and its integral using the specified boundary condition at
        value of variable = ordinate.
        Returns a tuple of - (derivative, function and integral) wrt vectdiff

        

## get_motion_params._process_vector_differential#if:condition != 0 {lead}
Make sure boundary condition is independent of 'variable'

## get_motion_params._process_vector_differential#if:vectdiff == Vector(0) {lead}
Special case of vectdiff == 0

## get_motion_params._process_vector_differential#assign:vectdiff1 {lead}
Express vectdiff completely in condition's frame to give vectdiff1

## get_motion_params._process_vector_differential#assign:vectdiff2 {lead}
Find derivative of vectdiff

## get_motion_params._process_vector_differential#assign:vectdiff0 {lead}
Integrate and use boundary condition

## get_motion_params._process_vector_differential#for:dim in frame/assign:vectdiff0 {lead}
Indefinite integral of 'function1' wrt 'variable', using
the given initial condition (ordinate, abscissa).

## get_motion_params._process_vector_differential#return {lead}
Return tuple

## get_motion_params#call:_check_frame {lead}
\#Function body

## get_motion_params#if:'acceleration' in kwargs {lead}
Decide mode of operation based on user's input

## get_motion_params#assign:conditions {lead}
All the possible parameters in kwargs
Not all are required for every case
If not specified, set to default values(may or may not be used in
calculations)
