---
style: plain
---

## EllipticCurve {doc}

    Create the following Elliptic Curve over domain.

    `y^{2} + a_{1} x y + a_{3} y = x^{3} + a_{2} x^{2} + a_{4} x + a_{6}`

    The default domain is ``QQ``. If no coefficient ``a1``, ``a2``, ``a3``,
    it create curve as following form.

    `y^{2} = x^{3} + a_{4} x + a_{6}`

    Examples
    ========

    References
    ==========

    .. [1] J. Silverman "A Friendly Introduction to Number Theory" Third Edition
    .. [2] http://mathworld.wolfram.com/EllipticDiscriminant.html
    .. [3] G. Hardy, E. Wright "An Introduction to the Theory of Numbers" Sixth Edition

    

## EllipticCurve.__init__#assign:b2 {lead}
Calculate discriminant

## EllipticCurve.points_x {doc}
Returns points on with curve where xcoordinate = x

## EllipticCurve.is_singular {doc}

        Return True if curve discriminant is equal to zero.
        

## EllipticCurve.rank {doc}

        Number of independent points of infinite order.

        For Finite field, it must be 0.
        

## EllipticCurvePoint.order {doc}

        Return point order n where nP = 0.

        

## EllipticCurvePoint.order#if:self.y == 0 {trail}
P = -P

## EllipticCurvePoint.order#if:p.y == -self.y {trail}
2P = -P
