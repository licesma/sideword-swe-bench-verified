---
style: plain
---

## _roots {doc}
 like roots, but works on higher-order polynomials. 

## LinearTimeInvariant {doc}
A common class for all the Linear Time-Invariant Dynamical Systems.

## LinearTimeInvariant.__new__ {lead}
Users should not directly interact with this class.

## LinearTimeInvariant.is_SISO {doc}
Returns `True` if the passed LTI system is SISO else returns False.

## SISOLinearTimeInvariant {doc}
A common class for all the SISO Linear Time-Invariant Dynamical Systems.

## SISOLinearTimeInvariant._is_SISO {lead}
Users should not directly interact with this class.

## MIMOLinearTimeInvariant {doc}
A common class for all the MIMO Linear Time-Invariant Dynamical Systems.

## MIMOLinearTimeInvariant._is_SISO {lead}
Users should not directly interact with this class.

## TransferFunction.__truediv__#if:isinstance(other, Parallel) and len(other.args) == 2 and isinstance(other.args[0], TransferFunction) and isinstance(other.args[1], (Series, TransferFunction))/if:other.args[1] == self/return {lead}
plant and controller with unit feedback.

## Series.to_expr {doc}
Returns the equivalent ``Expr`` object.

## _mat_mul_compatible {doc}
To check whether shapes are compatible for matrix mul.

## MIMOSeries.num_inputs {doc}
Returns the number of input signals of the series system.

## MIMOSeries.num_outputs {doc}
Returns the number of output signals of the series system.

## MIMOSeries.shape {doc}
Returns the shape of the equivalent MIMO system.

## MIMOSeries.__mul__#if:isinstance(other, MIMOSeries)/return/arg:*other_arg_list {trail}
A*B = MIMOSeries(B, A)

## Parallel.to_expr {doc}
Returns the equivalent ``Expr`` object.

## MIMOParallel.num_inputs {doc}
Returns the number of input signals of the parallel system.

## MIMOParallel.num_outputs {doc}
Returns the number of output signals of the parallel system.

## MIMOParallel.shape {doc}
Returns the shape of the equivalent MIMO system.

## Feedback.sign {doc}

        Returns the type of MIMO Feedback model. ``1``
        for Positive and ``-1`` for Negative.
        

## Feedback.doit#assign:F_n, unit {lead}
F_n and F_d are resultant TFs of num and den of Feedback.

## _is_invertible {doc}

    Checks whether a given pair of MIMO
    systems passed is invertible or not.
    

## MIMOFeedback.sign {doc}

        Returns the type of feedback interconnection of two models. ``1``
        for Positive and ``-1`` for Negative.
        

## _to_TFM {doc}
Private method to convert ImmutableMatrix to TransferFunctionMatrix efficiently

## TransferFunctionMatrix.__new__#if:isinstance(arg, (tuple, list, Tuple))/assign:arg {lead}
Making nested Tuple (sympy.core.containers.Tuple) from nested list or nested Python tuple

## TransferFunctionMatrix.transpose {doc}
Returns the transpose of the ``TransferFunctionMatrix`` (switched input and output layers).

## TransferFunctionMatrix._flat {doc}
Returns flattened list of args in TransferFunctionMatrix

## TransferFunctionMatrix._eval_evalf {doc}
Calls evalf() on each transfer function in the transfer function matrix

## TransferFunctionMatrix._eval_simplify {doc}
Simplifies the transfer function matrix

## TransferFunctionMatrix.expand {doc}
Expands the transfer function matrix
