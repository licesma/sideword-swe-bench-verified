---
style: plain
---

## <module> {doc}
Utility functions for classifying and solving
ordinary and partial differential equations.

Contains
========
_preprocess
ode_order
_desolve



## _preprocess#if:isinstance(expr, Pow)/if:(expr.exp).is_positive {lead}
if f(x)**p=0 then f(x)=0 (p>0)

## _desolve {doc}
This is a helper function to dsolve and pdsolve in the ode
    and pde modules.

    If the hint provided to the function is "default", then a dict with
    the following keys are returned

    'func'    - It provides the function for which the differential equation
                has to be solved. This is useful when the expression has
                more than one function in it.

    'default' - The default key as returned by classifier functions in ode
                and pde.py

    'hint'    - The hint given by the user for which the differential equation
                is to be solved. If the hint given by the user is 'default',
                then the value of 'hint' and 'default' is the same.

    'order'   - The order of the function as returned by ode_order

    'match'   - It returns the match as given by the classifier functions, for
                the default hint.

    If the hint provided to the function is not "default" and is not in
    ('all', 'all_Integral', 'best'), then a dict with the above mentioned keys
    is returned along with the keys which are returned when dict in
    classify_ode or classify_pde is set True

    If the hint given is in ('all', 'all_Integral', 'best'), then this function
    returns a nested dict, with the keys, being the set of classified hints
    returned by classifier functions, and the values being the dict of form
    as mentioned above.

    Key 'eq' is a common key to all the above mentioned hints which returns an
    expression if eq given by user is an Equality.

    See Also
    ========
    classify_ode(ode.py)
    classify_pde(pde.py)
    

## _desolve#if:prep or func is None {lead}
preprocess the equation and find func if not given

## _desolve#assign:type {lead}
type is an argument passed by the solve functions in ode and pde.py
that identifies whether the function caller is an ordinary
or partial differential equation. Accordingly corresponding
changes are made in the function.

## _desolve#if:kwargs.get('classify', True) {lead}
Magic that should only be used internally.  Prevents classify_ode from
being called more than it needs to be by passing its results through
recursive calls.

## _desolve#if:kwargs.get('classify', True)/else/assign:hints {lead}
Here is what all this means:

hint:    The hint method given to _desolve() by the user.
hints:   The dictionary of hints that match the DE, along with other
         information (including the internal pass-through magic).
default: The default hint to return, the first hint from allhints
         that matches the hint; obtained from classify_ode().
match:   Dictionary containing the match dictionary for each hint
         (the parts of the DE for solving).  When going through the
         hints in "all", this holds the match string for the current
         hint.
order:   The order of the DE, as determined by ode_order().

## _desolve#if:not hints['default']/if:hint not in allhints and hint != 'default' {lead}
classify_ode will set hints['default'] to None if no hints match.

## _desolve#if:not hints['default']/if:hint not in allhints and hint != 'default'/elif:hints['order'] == 0 {lead}
If dsolve can't solve the purely algebraic equation then dsolve will raise
ValueError

## _desolve#if:hint == 'default'/elif:hint in ('all', 'all_Integral', 'best')/if:hint == 'all_Integral'/for:k in ["1st_homogeneous_coeff_best", "1st_power_series", "lie_group", "2nd_power_series_ordinary", "2nd_power_series_regular"] {lead}
special cases

## _desolve#if:hint == 'default'/elif:hint not in allhints {trail}
and hint not in ('default', 'ordered_hints'):

## _desolve#if:hint == 'default'/else/assign:hints['hint'] {lead}
Key added to identify the hint needed to solve the equation
