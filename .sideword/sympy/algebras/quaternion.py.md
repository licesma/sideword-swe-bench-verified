---
style: plain
---

## Quaternion.from_axis_angle#return {lead}
note that this quaternion is already normalized by construction:
c^2 + (s*x)^2 + (s*y)^2 + (s*z)^2 = c^2 + s^2*(x^2 + y^2 + z^2) = c^2 + s^2 * 1 = c^2 + s^2 = 1
so, what we return is a normalized quaternion

## Quaternion.add#if:not isinstance(q2, Quaternion) {lead}
If q2 is a number or a SymPy expression instead of a quaternion

## Quaternion._generic_mul#if:not isinstance(q1, Quaternion) and not isinstance(q2, Quaternion) {lead}
None is a Quaternion:

## Quaternion._generic_mul#if:not isinstance(q1, Quaternion) {lead}
If q1 is a number or a SymPy expression instead of a quaternion

## Quaternion._generic_mul#if:not isinstance(q2, Quaternion) {lead}
If q2 is a number or a SymPy expression instead of a quaternion

## Quaternion._eval_conjugate {doc}
Returns the conjugate of the quaternion.

## Quaternion.norm {doc}
Returns the norm of the quaternion.

## Quaternion.norm#return {lead}
trigsimp is used to simplify sin(x)^2 + cos(x)^2 (these terms
arise when from_axis_angle is used).

## Quaternion.normalize {doc}
Returns the normalized form of the quaternion.

## Quaternion.inverse {doc}
Returns the inverse of the quaternion.

## Quaternion.exp#assign:q {lead}
exp(q) = e^a(cos||v|| + v/||v||*sin||v||)

## Quaternion._ln#assign:q {lead}
_ln(q) = _ln||q|| + v/||v||*arccos(a/||q||)

## Quaternion.pow_cos_sin#assign:q {lead}
q = ||q||*(cos(a) + u*sin(a))
q^p = ||q||^p * (cos(p*a) + u*sin(p*a))

## Quaternion.integrate#return {lead}
TODO: is this expression correct?

## Quaternion.rotate_point#if:isinstance(r, tuple)/assign:q {lead}
if r is of the form (vector, angle)

## Quaternion.rotate_point#if:isinstance(r, tuple)/else/assign:q {lead}
if r is a quaternion

## Quaternion.to_axis_angle#assign:s {lead}
Since quaternion is normalised, q.a is less than 1.
