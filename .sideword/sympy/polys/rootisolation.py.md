---
style: plain
---

## <module> {doc}
Real and complex root isolation and refinement algorithms. 

## dup_root_upper_bound {doc}
Compute the LMQ upper bound for the positive roots of `f`;
       LMQ (Local Max Quadratic) was developed by Akritas-Strzebonski-Vigklas.

    References
    ==========
    .. [1] Alkiviadis G. Akritas: "Linear and Quadratic Complexity Bounds on the
        Values of the Positive Roots of Polynomials"
        Journal of Universal Computer Science, Vol. 15, No. 3, 523-537, 2009.
    

## dup_root_lower_bound {doc}
Compute the LMQ lower bound for the positive roots of `f`;
       LMQ (Local Max Quadratic) was developed by Akritas-Strzebonski-Vigklas.

       References
       ==========
       .. [1] Alkiviadis G. Akritas: "Linear and Quadratic Complexity Bounds on the
              Values of the Positive Roots of Polynomials"
              Journal of Universal Computer Science, Vol. 15, No. 3, 523-537, 2009.
    

## dup_cauchy_upper_bound {doc}

    Compute the Cauchy upper bound on the absolute value of all roots of f,
    real or complex.

    References
    ==========
    .. [1] https://en.wikipedia.org/wiki/Geometrical_properties_of_polynomial_roots#Lagrange's_and_Cauchy's_bounds
    

## dup_cauchy_upper_bound#if:K.is_ZZ/elif:not K.is_QQ or K.is_RR or K.is_CC/raise:DomainError {lead}
We need to compute absolute value, and we are not supporting cases
where this would take us outside the domain (or its quotient field).

## dup_cauchy_upper_bound#if:len(f) == 1/return {lead}
Monomial. All roots are zero.

## dup_cauchy_lower_bound {doc}
Compute the Cauchy lower bound on the absolute value of all non-zero
       roots of f, real or complex.

## dup_mignotte_sep_bound_squared {doc}

    Return the square of the Mignotte lower bound on separation between
    distinct roots of f. The square is returned so that the bound lies in
    K or its quotient field.

    References
    ==========

    .. [1] Mignotte, Maurice. "Some useful bounds." Computer algebra.
        Springer, Vienna, 1982. 259-263.
        http://people.dm.unipi.it/gianni/AC-EAG/Mignotte.pdf
    

## dup_mignotte_sep_bound_squared#if:K.is_ZZ/elif:not K.is_QQ or K.is_RR or K.is_CC/raise:DomainError {lead}
We need to compute absolute value, and we are not supporting cases
where this would take us outside the domain (or its quotient field).

## _mobius_from_interval {doc}
Convert an open interval to a Mobius transform. 

## _mobius_to_interval {doc}
Convert a Mobius transform to an open interval. 

## dup_step_refine_real_root {doc}
One step of positive real root refinement algorithm. 

## dup_inner_refine_real_root {doc}
Refine a positive root of `f` given a Mobius transform or an interval. 

## dup_outer_refine_real_root {doc}
Refine a positive root of `f` given an interval `(s, t)`. 

## dup_refine_real_root {doc}
Refine real root's approximating interval to the given precision. 

## dup_inner_isolate_real_roots {doc}
Internal function for isolation positive roots up to given precision.

       References
       ==========
           1. Alkiviadis G. Akritas and Adam W. Strzebonski: A Comparative Study of Two Real Root
           Isolation Methods . Nonlinear Analysis: Modelling and Control, Vol. 10, No. 4, 297-304, 2005.
           2. Alkiviadis G. Akritas, Adam W. Strzebonski and Panagiotis S. Vigklas: Improving the
           Performance of the Continued Fractions Method Using new Bounds of Positive Roots. Nonlinear
           Analysis: Modelling and Control, Vol. 13, No. 3, 265-279, 2008.
    

## _discard_if_outside_interval {doc}
Discard an isolating interval if outside ``(inf, sup)``. 

## dup_inner_isolate_positive_roots {doc}
Iteratively compute disjoint positive root isolation intervals. 

## dup_inner_isolate_negative_roots {doc}
Iteratively compute disjoint negative root isolation intervals. 

## _isolate_zero {doc}
Handle special case of CF algorithm when ``f`` is homogeneous. 

## dup_isolate_real_roots_sqf {doc}
Isolate real roots of a square-free polynomial using the Vincent-Akritas-Strzebonski (VAS) CF approach.

       References
       ==========
       .. [1] Alkiviadis G. Akritas and Adam W. Strzebonski: A Comparative
              Study of Two Real Root Isolation Methods. Nonlinear Analysis:
              Modelling and Control, Vol. 10, No. 4, 297-304, 2005.
       .. [2] Alkiviadis G. Akritas, Adam W. Strzebonski and Panagiotis S.
              Vigklas: Improving the Performance of the Continued Fractions
              Method Using New Bounds of Positive Roots. Nonlinear Analysis:
              Modelling and Control, Vol. 13, No. 3, 265-279, 2008.

    

## dup_isolate_real_roots {doc}
Isolate real roots using Vincent-Akritas-Strzebonski (VAS) continued fractions approach.

       References
       ==========

       .. [1] Alkiviadis G. Akritas and Adam W. Strzebonski: A Comparative
              Study of Two Real Root Isolation Methods. Nonlinear Analysis:
              Modelling and Control, Vol. 10, No. 4, 297-304, 2005.
       .. [2] Alkiviadis G. Akritas, Adam W. Strzebonski and Panagiotis S.
              Vigklas: Improving the Performance of the Continued Fractions
              Method Using New Bounds of Positive Roots.
              Nonlinear Analysis: Modelling and Control, Vol. 13, No. 3, 265-279, 2008.

    

## dup_isolate_real_roots_list {doc}
Isolate real roots of a list of square-free polynomial using Vincent-Akritas-Strzebonski (VAS) CF approach.

       References
       ==========

       .. [1] Alkiviadis G. Akritas and Adam W. Strzebonski: A Comparative
              Study of Two Real Root Isolation Methods. Nonlinear Analysis:
              Modelling and Control, Vol. 10, No. 4, 297-304, 2005.
       .. [2] Alkiviadis G. Akritas, Adam W. Strzebonski and Panagiotis S.
              Vigklas: Improving the Performance of the Continued Fractions
              Method Using New Bounds of Positive Roots.
              Nonlinear Analysis: Modelling and Control, Vol. 13, No. 3, 265-279, 2008.

    

## _disjoint_p {doc}
Check if Mobius transforms define disjoint intervals. 

## _real_isolate_and_disjoin {doc}
Isolate real roots of a list of polynomials and disjoin intervals. 

## dup_count_real_roots {doc}
Returns the number of distinct real roots of ``f`` in ``[inf, sup]``. 

## OO {trail}
Origin of (re, im) coordinate system

## Q1 {trail}
Quadrant #1 (++): re > 0 and im > 0

## Q2 {trail}
Quadrant #2 (-+): re < 0 and im > 0

## Q3 {trail}
Quadrant #3 (--): re < 0 and im < 0

## Q4 {trail}
Quadrant #4 (+-): re > 0 and im < 0

## A1 {trail}
Axis #1 (+0): re > 0 and im = 0

## A2 {trail}
Axis #2 (0+): re = 0 and im > 0

## A3 {trail}
Axis #3 (-0): re < 0 and im = 0

## A4 {trail}
Axis #4 (0-): re = 0 and im < 0

## _rules_simple#key:(Q1, Q1) {lead}
Q --> Q (same) => no change

## _rules_simple#key:(A1, Q1) {lead}
A -- CCW --> Q => +1/4 (CCW)

## _rules_simple#key:(A1, Q4) {lead}
A --  CW --> Q => -1/4 (CCW)

## _rules_simple#key:(Q1, A2) {lead}
Q -- CCW --> A => +1/4 (CCW)

## _rules_simple#key:(Q1, A1) {lead}
Q --  CW --> A => -1/4 (CCW)

## _rules_simple#key:(Q1, Q2) {lead}
Q -- CCW --> Q => +1/2 (CCW)

## _rules_simple#key:(Q1, Q4) {lead}
Q --  CW --> Q => -1/2 (CW)

## _rules_ambiguous#key:(A1, OO, Q1) {lead}
A -- CCW --> Q => { +1/4 (CCW), -9/4 (CW) }

## _rules_ambiguous#key:(A1, OO, Q4) {lead}
A --  CW --> Q => { -1/4 (CCW), +7/4 (CW) }

## _rules_ambiguous#key:(Q1, OO, A2) {lead}
Q -- CCW --> A => { +1/4 (CCW), -9/4 (CW) }

## _rules_ambiguous#key:(Q1, OO, A1) {lead}
Q --  CW --> A => { -1/4 (CCW), +7/4 (CW) }

## _rules_ambiguous#key:(A1, A3) {lead}
A --  OO --> A => { +1 (CCW), -1 (CW) }

## _rules_ambiguous#key:(Q1, Q3) {lead}
Q -- DIA --> Q => { +1 (CCW), -1 (CW) }

## _rules_ambiguous#key:(A1, A2) {lead}
A --- R ---> A => { +1/2 (CCW), -3/2 (CW) }

## _rules_ambiguous#key:(A1, A4) {lead}
A --- L ---> A => { +3/2 (CCW), -1/2 (CW) }

## _rules_ambiguous#key:(Q1, A3) {lead}
Q --- 1 ---> A => { +3/4 (CCW), -5/4 (CW) }

## _rules_ambiguous#key:(Q1, A4) {lead}
Q --- 2 ---> A => { +5/4 (CCW), -3/4 (CW) }

## _rules_ambiguous#key:(A1, Q3) {lead}
A --- 1 ---> Q => { +5/4 (CCW), -3/4 (CW) }

## _rules_ambiguous#key:(A1, Q2) {lead}
A --- 2 ---> Q => { +3/4 (CCW), -5/4 (CW) }

## _rules_ambiguous#key:(Q1, OO, Q2) {lead}
Q --> OO --> Q => { +1/2 (CCW), -3/2 (CW) }

## _rules_ambiguous#key:(Q1, OO, Q4) {lead}
Q --> OO --> Q => { +3/2 (CCW), -1/2 (CW) }

## _rules_ambiguous#key:(A1, OO, A1) {lead}
A --> OO --> A => { +2 (CCW), 0 (CW) }

## _rules_ambiguous#key:(Q1, OO, Q1) {lead}
Q --> OO --> Q => { +2 (CCW), 0 (CW) }

## _classify_point {doc}
Return the half-axis (or origin) on which (re, im) point is located. 

## _intervals_to_quadrants {doc}
Generate a sequence of extended quadrants from a list of critical points. 

## _traverse_quadrants {doc}
Transform sequences of quadrants to a sequence of rules. 

## _reverse_intervals {doc}
Reverse intervals for traversal from right to left and from top to bottom. 

## _winding_number {doc}
Compute the winding number of the input polynomial, i.e. the number of roots. 

## dup_count_complex_roots {doc}
Count all roots in [u + v*I, s + t*I] rectangle using Collins-Krandick algorithm. 

## _vertical_bisection {doc}
Vertical bisection step in Collins-Krandick root isolation algorithm. 

## _horizontal_bisection {doc}
Horizontal bisection step in Collins-Krandick root isolation algorithm. 

## _depth_first_select {doc}
Find a rectangle of minimum area for bisection. 

## _rectangle_small_p {doc}
Return ``True`` if the given rectangle is small enough. 

## dup_isolate_complex_roots_sqf {doc}
Isolate complex roots of a square-free polynomial using Collins-Krandick algorithm. 

## dup_isolate_all_roots_sqf {doc}
Isolate real and complex roots of a square-free polynomial ``f``. 

## dup_isolate_all_roots {doc}
Isolate real and complex roots of a non-square-free polynomial ``f``. 

## RealInterval {doc}
A fully qualified representation of a real isolation interval. 

## RealInterval.__init__ {doc}
Initialize new real interval with complete information. 

## RealInterval.a {doc}
Return the position of the left end. 

## RealInterval.b {doc}
Return the position of the right end. 

## RealInterval.dx {doc}
Return width of the real isolating interval. 

## RealInterval.center {doc}
Return the center of the real isolating interval. 

## RealInterval.max_denom {doc}
Return the largest denominator occurring in either endpoint. 

## RealInterval.as_tuple {doc}
Return tuple representation of real isolating interval. 

## RealInterval.__contains__ {doc}

        Say whether a complex number belongs to this real interval.

        Parameters
        ==========

        item : pair (re, im) or number re
            Either a pair giving the real and imaginary parts of the number,
            or else a real number.

        

## RealInterval.is_disjoint {doc}
Return ``True`` if two isolation intervals are disjoint. 

## RealInterval._inner_refine {doc}
Internal one step real root refinement procedure. 

## RealInterval.refine_disjoint {doc}
Refine an isolating interval until it is disjoint with another one. 

## RealInterval.refine_size {doc}
Refine an isolating interval until it is of sufficiently small size. 

## RealInterval.refine_step {doc}
Perform several steps of real root refinement algorithm. 

## RealInterval.refine {doc}
Perform one step of real root refinement algorithm. 

## ComplexInterval.__init__ {doc}
Initialize new complex interval with complete information. 

## ComplexInterval.__init__#assign:self.a, self.b {lead}
a and b are the SW and NE corner of the bounding interval,
(ax, ay) and (bx, by), respectively, for the NON-CONJUGATE
root (the one with the positive imaginary part); when working
with the conjugate, the a and b value are still non-negative
but the ay, by are reversed and have oppositite sign

## ComplexInterval.ax {doc}
Return ``x`` coordinate of south-western corner. 

## ComplexInterval.ay {doc}
Return ``y`` coordinate of south-western corner. 

## ComplexInterval.bx {doc}
Return ``x`` coordinate of north-eastern corner. 

## ComplexInterval.by {doc}
Return ``y`` coordinate of north-eastern corner. 

## ComplexInterval.dx {doc}
Return width of the complex isolating interval. 

## ComplexInterval.dy {doc}
Return height of the complex isolating interval. 

## ComplexInterval.center {doc}
Return the center of the complex isolating interval. 

## ComplexInterval.max_denom {doc}
Return the largest denominator occurring in either endpoint. 

## ComplexInterval.as_tuple {doc}
Return tuple representation of the complex isolating
        interval's SW and NE corners, respectively. 

## ComplexInterval.conjugate {doc}
This complex interval really is located in lower half-plane. 

## ComplexInterval.__contains__ {doc}

        Say whether a complex number belongs to this complex rectangular
        region.

        Parameters
        ==========

        item : pair (re, im) or number re
            Either a pair giving the real and imaginary parts of the number,
            or else a real number.

        

## ComplexInterval.is_disjoint {doc}
Return ``True`` if two isolation intervals are disjoint. 

## ComplexInterval.is_disjoint#if:self.conj != other.conj {trail}
above and below real axis

## ComplexInterval._inner_refine {doc}
Internal one step complex root refinement procedure. 

## ComplexInterval.refine_disjoint {doc}
Refine an isolating interval until it is disjoint with another one. 

## ComplexInterval.refine_size {doc}
Refine an isolating interval until it is of sufficiently small size. 

## ComplexInterval.refine_step {doc}
Perform several steps of complex root refinement algorithm. 

## ComplexInterval.refine {doc}
Perform one step of complex root refinement algorithm. 
