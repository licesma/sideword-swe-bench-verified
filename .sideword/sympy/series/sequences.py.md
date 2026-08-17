---
style: plain
---

## SeqBase {lead}
\##############################################################################
                           SEQUENCES                                        #
\##############################################################################

## SeqBase {doc}
Base class for sequences

## SeqBase._start_key {doc}
Return start (if possible) else S.Infinity.

        adapted from Set._infimum_key
        

## SeqBase._intersect_interval {doc}
Returns start and stop.

        Takes intersection over the two intervals.
        

## SeqBase.gen {doc}
Returns the generator for the sequence

## SeqBase.interval {doc}
The interval on which the sequence is defined

## SeqBase.start {doc}
The starting point of the sequence. This point is included

## SeqBase.stop {doc}
The ending point of the sequence. This point is included

## SeqBase.length {doc}
Length of the sequence

## SeqBase.variables {doc}
Returns a tuple of variables that are bounded

## SeqBase.coeff {doc}
Returns the coefficient at point pt

## SeqBase._add {doc}

        Should only be used internally.

        Explanation
        ===========

        self._add(other) returns a new, term-wise added sequence if self
        knows how to add with other, otherwise it returns ``None``.

        ``other`` should only be a sequence object.

        Used within :class:`SeqAdd` class.
        

## SeqBase._mul {doc}

        Should only be used internally.

        Explanation
        ===========

        self._mul(other) returns a new, term-wise multiplied sequence if self
        knows how to multiply with other, otherwise it returns ``None``.

        ``other`` should only be a sequence object.

        Used within :class:`SeqMul` class.
        

## EmptySequence.coeff_mul {doc}
See docstring of SeqBase.coeff_mul

## SeqPer._add {doc}
See docstring of SeqBase._add

## SeqPer._mul {doc}
See docstring of SeqBase._mul

## SeqPer.coeff_mul {doc}
See docstring of SeqBase.coeff_mul

## SeqFormula._add {doc}
See docstring of SeqBase._add

## SeqFormula._mul {doc}
See docstring of SeqBase._mul

## SeqFormula.coeff_mul {doc}
See docstring of SeqBase.coeff_mul

## RecursiveSeq.__new__#assign:prev_ys {lead}
Find all applications of y in the recurrence and check that:
  1. The function y is only being used with a single argument; and
  2. All arguments are n + k for constant negative integers k.

## RecursiveSeq._recurrence {doc}
Equation defining recurrence.

## RecursiveSeq.recurrence {doc}
Equation defining recurrence.

## RecursiveSeq.yn {doc}
Applied function representing the nth term

## RecursiveSeq.y {doc}
Undefined function for the nth term of the sequence

## RecursiveSeq.n {doc}
Sequence index symbol

## RecursiveSeq.initial {doc}
The initial values of the sequence

## RecursiveSeq.start {doc}
The starting point of the sequence. This point is included

## RecursiveSeq.stop {doc}
The ending point of the sequence. (oo)

## RecursiveSeq.interval {doc}
Interval on which sequence is defined.

## RecursiveSeq._eval_coeff#for:current in range(len(self.cache), index + 1)/assign:seq_index {lead}
Use xreplace over subs for performance.
See issue #10697.

## SeqExprOp {lead}
\##############################################################################
                           OPERATIONS                                       #
\##############################################################################

## SeqExprOp.gen {doc}
Generator for the sequence.

        returns a tuple of generators of all the argument sequences.
        

## SeqExprOp.interval {doc}
Sequence is defined on the intersection
        of all the intervals of respective sequences
        

## SeqExprOp.variables {doc}
Cumulative of all the bound variables

## SeqAdd.__new__#assign:args~1 {lead}
flatten inputs

## SeqAdd.__new__._flatten {lead}
adapted from sympy.sets.sets.Union

## SeqAdd.__new__#if:not args {lead}
Addition of no sequences is EmptySequence

## SeqAdd.__new__#if:evaluate {lead}
reduce using known rules

## SeqAdd.reduce {doc}
Simplify :class:`SeqAdd` using known rules.

        Iterates through all pairs and ask the constituent
        sequences if they can simplify themselves with any other constituent.

        Notes
        =====

        adapted from ``Union.reduce``

        

## SeqAdd.reduce#while:new_args/for:id1, s in enumerate(args)/for:id2, t in enumerate(args)/if:new_seq is not None {lead}
This returns None if s does not know how to add
with t. Returns the newly added sequence otherwise

## SeqAdd._eval_coeff {doc}
adds up the coefficients of all the sequences at point pt

## SeqMul.__new__#assign:args~1 {lead}
flatten inputs

## SeqMul.__new__._flatten {lead}
adapted from sympy.sets.sets.Union

## SeqMul.__new__#if:not args {lead}
Multiplication of no sequences is EmptySequence

## SeqMul.__new__#if:evaluate {lead}
reduce using known rules

## SeqMul.reduce {doc}
Simplify a :class:`SeqMul` using known rules.

        Explanation
        ===========

        Iterates through all pairs and ask the constituent
        sequences if they can simplify themselves with any other constituent.

        Notes
        =====

        adapted from ``Union.reduce``

        

## SeqMul.reduce#while:new_args/for:id1, s in enumerate(args)/for:id2, t in enumerate(args)/if:new_seq is not None {lead}
This returns None if s does not know how to multiply
with t. Returns the newly multiplied sequence otherwise

## SeqMul._eval_coeff {doc}
multiplies the coefficients of all the sequences at point pt
