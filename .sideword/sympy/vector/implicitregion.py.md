---
style: plain
---

## ImplicitRegion.rational_parametrization#if:degree == 2 {lead}
Finding the (n - 1) fold point of the monoid of degree

## ImplicitRegion.rational_parametrization#if:degree == 2/if:reg_point is not None {lead}
For degree 2 curves, either a regular point or a singular point can be used.

## ImplicitRegion.rational_parametrization#if:degree == 2/if:reg_point is not None/if:isinstance(point, Point) {lead}
Using point provided by the user as regular point

## ImplicitRegion.rational_parametrization#if:len(point) == 0/raise:NotImplementedError {lead}
The region in not a monoid

## ImplicitRegion.rational_parametrization#for:i, var in enumerate(self.variables) {lead}
Shifting the region such that fold point moves to origin

## ImplicitRegion.rational_parametrization#if:len(self.variables) == 2/if:parameter1 == 's'/assign:s {lead}
To avoid name conflict between parameters

## ImplicitRegion.rational_parametrization#if:len(self.variables) == 2/elif:len(self.variables) == 3/if:parameter1 == 'r' or parameter2 == 'r'/assign:r {lead}
To avoid name conflict between parameters
