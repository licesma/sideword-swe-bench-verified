---
style: plain
---

## <module> {doc}

Singularities
=============

This module implements algorithms for finding singularities for a function
and identifying types of functions.

The differential calculus methods in this module include methods to identify
the following function types in the given ``Interval``:
- Increasing
- Strictly Increasing
- Decreasing
- Strictly Decreasing
- Monotonic



## monotonicity_helper {lead}
\##########################################################################
\##################### DIFFERENTIAL CALCULUS METHODS ######################
\##########################################################################

## monotonicity_helper {doc}

    Helper function for functions checking function monotonicity.

    It returns a boolean indicating whether the interval in which
    the function's derivative satisfies given predicate is a superset
    of the given interval.
    
