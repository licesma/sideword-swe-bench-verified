---
style: plain
---

## <module> {doc}

=============================
Custom spines with axisartist
=============================

This example showcases the use of :mod:`.axisartist` to draw spines at custom
positions (here, at ``y = 0``).

Note, however, that it is simpler to achieve this effect using standard
`.Spine` methods, as demonstrated in
:doc:`/gallery/spines/centered_spines_with_arrows`.

.. redirect-from:: /gallery/axisartist/simple_axisline2


## gs {lead}
To construct axes of two different classes, we need to use gridspec (or
MATLAB-style add_subplot calls).

## <module>#assign:ax0.axis["y=0"] {lead}
Make a new axis along the first (x) axis which passes through y=0.

## <module>#call:ax0.axis["bottom", "top", "right"].set_visible {lead}
Make other axis invisible.

## ax1 {lead}
Alternatively, one can use AxesZero, which automatically sets up two
additional axis, named "xzero" (the y=0 axis) and "yzero" (the x=0 axis).

## <module>#call:ax1.axis["xzero"].set_visible {lead}
"xzero" and "yzero" default to invisible; make xzero axis visible.

## <module>#call:ax1.axis["bottom", "top", "right"].set_visible {lead}
Make other axis invisible.

## x {lead}
Draw some sample data.
