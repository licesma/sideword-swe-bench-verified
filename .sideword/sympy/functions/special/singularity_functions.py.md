---
style: plain
---

## SingularityFunction {lead}
\##############################################################################
\############################ SINGULARITY FUNCTION ############################
\##############################################################################

## SingularityFunction.fdiff {doc}

        Returns the first derivative of a DiracDelta Function.

        Explanation
        ===========

        The difference between ``diff()`` and ``fdiff()`` is: ``diff()`` is the
        user-level function and ``fdiff()`` is an object method. ``fdiff()`` is
        a convenience method available in the ``Function`` class. It returns
        the derivative of the function without considering the chain rule.
        ``diff(function, x)`` calls ``Function._eval_derivative`` which in turn
        calls ``fdiff()`` internally to compute the derivative of the function.

        

## SingularityFunction._eval_rewrite_as_Piecewise {doc}

        Converts a Singularity Function expression into its Piecewise form.

        

## SingularityFunction._eval_rewrite_as_Heaviside {doc}

        Rewrites a Singularity Function expression using Heavisides and DiracDeltas.

        
