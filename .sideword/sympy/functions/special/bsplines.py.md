---
style: plain
---

## _ivl {doc}
return the interval corresponding to the condition

    Conditions in spline's Piecewise give the range over
    which an expression is valid like (lo <= x) & (x <= hi).
    This function returns (lo, hi).
    

## _add_splines {doc}
Construct c*b1 + d*b2.

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/assign:p1 {lead}
Just combining the Piecewise without any fancy optimization

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/assign:p2args {lead}
Search all Piecewise arguments except (0, True)

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1] {lead}
This merging algorithm assumes the conditions in
p1 and p2 are sorted

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/for:i, arg2 in enumerate(p2args) {lead}
Check p2 for matching conditions that can be merged

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/for:i, arg2 in enumerate(p2args)/if:cond2 == cond/assign:expr {lead}
Conditions match, join expressions

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/for:i, arg2 in enumerate(p2args)/if:cond2 == cond/del:p2args[i] {lead}
Remove matching element

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/for:i, arg2 in enumerate(p2args)/if:cond2 == cond/break {lead}
No need to check the rest

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/for:i, arg2 in enumerate(p2args)/if:cond2 == cond/elif:lower_2 < lower and upper_2 <= lower/call:new_args.append {lead}
Check if arg2 condition smaller than arg1,
add to new_args by itself (no match expected
in p1)

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/for:arg in p1.args[:-1]/call:new_args.append {lead}
Checked all, add expr and cond

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/call:new_args.extend {lead}
Add remaining items from p2args

## _add_splines#if:b1 == S.Zero or c == S.Zero/else/call:new_args.append {lead}
Add final (0, True)

## bspline_basis#assign:xvar {lead}
make sure x has no assumptions so conditions don't evaluate

## bspline_basis#return {lead}
return result with user-given x

## interpolating_spline#assign:d {lead}
Input sanitization

## interpolating_spline#if:d.is_odd {lead}
Evaluating knots value

## interpolating_spline#assign:ival {lead}
Sorting the intervals
 ival contains the end-points of each interval
