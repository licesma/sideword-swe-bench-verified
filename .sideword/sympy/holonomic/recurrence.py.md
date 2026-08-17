---
style: plain
---

## <module> {doc}
Recurrence Operators

## RecurrenceOperatorAlgebra.base {lead}
the base ring for the algebra

## RecurrenceOperatorAlgebra.shift_operator {lead}
the operator representing shift i.e. `Sn`

## RecurrenceOperator.parent {lead}
the parent ring for this operator
must be an RecurrenceOperatorAlgebra object

## RecurrenceOperator.__init__#if:isinstance(list_of_poly, list) {lead}
sequence of polynomials in n for each power of Sn
represents the operator
convert the expressions into ring elements using from_sympy

## RecurrenceOperator.__mul__ {doc}

        Multiplies two Operators and returns another
        RecurrenceOperator instance using the commutation rule
        Sn * a(n) = a(n + 1) * Sn
        

## RecurrenceOperator.__mul__#if:not isinstance(other, RecurrenceOperator)/else {post}
multiply a polynomial `b` with a list of polynomials

## RecurrenceOperator.__mul__._mul_Sni_b {lead}
compute Sn^i * b

## RecurrenceOperator.__mul__#for:i in range(1, len(listofself))/assign:listofother {lead}
find Sn^i * b in ith iteration

## RecurrenceOperator.__mul__#for:i in range(1, len(listofself))/assign:sol {lead}
solution = solution + listofself[i] * (Sn^i * b)

## RecurrenceOperator.__pow__#if:self.listofpoly == self.parent.shift_operator.listofpoly {lead}
if self is `Sn`

## HolonomicSequence {doc}

    A Holonomic Sequence is a type of sequence satisfying a linear homogeneous
    recurrence relation with Polynomial coefficients. Alternatively, A sequence
    is Holonomic if and only if its generating function is a Holonomic Function.
    
