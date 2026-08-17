---
style: plain
---

## <module> {doc}

============
Artist tests
============

Test unit support with each of the Matplotlib primitive artist types.

The axis handles unit conversions and the artists keep a pointer to their axis
parent. You must initialize the artists with the axis instance if you want to
use them with unit data, or else they will not know how to convert the units
to scalars.

.. only:: builder_html

   This example requires :download:`basic_units.py <basic_units.py>`


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## verts {lead}
test a line collection
Not supported at present.

## <module>#if:0~1/for:i in range(10)/call:verts.append {lead}
a random line segment in inches

## line {lead}
test a plain-ol-line

## rect {lead}
test a patch
Not supported at present.

## <module>#call:ax.grid {lead}
ax.xaxis.set_units(inch)
