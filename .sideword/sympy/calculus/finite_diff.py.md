---
style: plain
---

## <module> {doc}

Finite difference weights
=========================

This module implements an algorithm for efficient generation of finite
difference weights for ordinary differentials of functions for
derivatives from 0 (interpolation) up to arbitrary order.

The core algorithm is provided in the finite difference weight generating
function (``finite_diff_weights``), and two convenience functions are provided
for:

- estimating a derivative (or interpolate) directly from a series of points
    is also provided (``apply_finite_diff``).
- differentiating by using finite difference approximations
    (``differentiate_finite``).



## finite_diff_weights#if:order < 0 {lead}
The notation below closely corresponds to the one used in the paper.

## apply_finite_diff#assign:N {lead}
In the original paper the following holds for the notation:
M = order
N = len(x_list) - 1

## _as_finite_diff#if:not iterable(points)/if:order % 2 == 0 {lead}
points is simply the step-size, let's make it a
equidistant sequence centered around x0

## _as_finite_diff#if:not iterable(points)/if:order % 2 == 0/assign:points {lead}
even order => odd number of points, grid point included

## _as_finite_diff#if:not iterable(points)/if:order % 2 == 0/else/assign:points {lead}
odd order => even number of points, half-way wrt grid point

## differentiate_finite#param:kwargs {lead}
points=1, x0=None, wrt=None, evaluate=True, #Py2:

## differentiate_finite#assign:points {lead}
Key-word only arguments only available in Python 3
