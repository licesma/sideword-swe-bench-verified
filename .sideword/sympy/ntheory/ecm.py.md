---
style: plain
---

## Point {lead}
----------------------------------------------------------------------------#
                                                                           #
                  Lenstra's Elliptic Curve Factorization                   #
                                                                           #
----------------------------------------------------------------------------#

## Point {doc}
Montgomery form of Points in an elliptic curve.
    In this form, the addition and doubling of points
    does not need any y-coordinate information thus
    decreasing the number of operations.
    Using Montgomery form we try to perform point addition
    and doubling in least amount of multiplications.

    The elliptic curve used here is of the form
    (E : b*y**2*z = x**3 + a*x**2*z + x*z**2).
    The a_24 parameter is equal to (a + 2)/4.

    References
    ==========

    .. [1]  http://www.hyperelliptic.org/tanja/SHARCS/talks06/Gaj.pdf
    

## Point.__init__ {doc}

        Initial parameters for the Point class.

        Parameters
        ==========

        x_cord : X coordinate of the Point
        z_cord : Z coordinate of the Point
        a_24 : Parameter of the elliptic curve in Montgomery form
        mod : modulus
        

## Point.__eq__ {doc}
Two points are equal if X/Z of both points are equal
        

## _ecm_one_factor {doc}
Returns one factor of n using
    Lenstra's 2 Stage Elliptic curve Factorization
    with Suyama's Parameterization. Here Montgomery
    arithmetic is used for fast computation of addition
    and doubling of points in elliptic curve.

    This ECM method considers elliptic curves in Montgomery
    form (E : b*y**2*z = x**3 + a*x**2*z + x*z**2) and involves
    elliptic curve operations (mod N), where the elements in
    Z are reduced (mod N). Since N is not a prime, E over FF(N)
    is not really an elliptic curve but we can still do point additions
    and doubling as if FF(N) was a field.

    Stage 1 : The basic algorithm involves taking a random point (P) on an
    elliptic curve in FF(N). The compute k*P using Montgomery ladder algorithm.
    Let q be an unknown factor of N. Then the order of the curve E, |E(FF(q))|,
    might be a smooth number that divides k. Then we have k = l * |E(FF(q))|
    for some l. For any point belonging to the curve E, |E(FF(q))|*P = O,
    hence k*P = l*|E(FF(q))|*P. Thus kP.z_cord = 0 (mod q), and the unknownn
    factor of N (q) can be recovered by taking gcd(kP.z_cord, N).

    Stage 2 : This is a continuation of Stage 1 if k*P != O. The idea utilize
    the fact that even if kP != 0, the value of k might miss just one large
    prime divisor of |E(FF(q))|. In this case we only need to compute the
    scalar multiplication by p to get p*k*P = O. Here a second bound B2
    restrict the size of possible values of p.

    Parameters
    ==========

    n : Number to be Factored
    B1 : Stage 1 Bound
    B2 : Stage 2 Bound
    max_curve : Maximum number of curves generated

    References
    ==========

    .. [1]  Carl Pomerance and Richard Crandall "Prime Numbers:
        A Computational Perspective" (2nd Ed.), page 344
    

## _ecm_one_factor#while:curve <= max_curve/assign:sigma {lead}
Suyama's Paramatrization

## _ecm_one_factor#while:curve <= max_curve/try/except:ValueError/return {lead}
If the mod_inverse(4*u_3*v, n) doesn't exist

## _ecm_one_factor#while:curve <= max_curve/if:g != 1 and g != n~1 {lead}
Stage 1 factor

## _ecm_one_factor#while:curve <= max_curve/if:g != 1 and g != n~1/elif:g == n {lead}
Stage 1 failure. Q.z = 0, Try another curve

## _ecm_one_factor#while:curve <= max_curve/assign:S[1] {lead}
Stage 2 - Improved Standard Continuation

## _ecm_one_factor#while:curve <= max_curve/for:r in range(B, B2, 2*D)/assign:T, R {lead}
Swap

## _ecm_one_factor#while:curve <= max_curve/if:g != 1 and g != n~2 {lead}
Stage 2 Factor found

## _ecm_one_factor#raise:ValueError {lead}
ECM failed, Increase the bounds
