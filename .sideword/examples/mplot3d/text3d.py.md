---
style: plain
---

## <module> {doc}

======================
Text annotations in 3D
======================

Demonstrates the placement of text annotations on a 3D plot.

Functionality shown:

    - Using the text function with three types of 'zdir' values: None, an axis
      name (ex. 'x'), or a direction tuple (ex. (1, 1, 0)).
    - Using the text function with the color keyword.

    - Using the text2D function to place text on a fixed position on the ax
      object.



## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## zdirs {lead}
Demo 1: zdir

## <module>#call:ax.text {lead}
Demo 2: color

## <module>#call:ax.text2D {lead}
Demo 3: text2D
Placement 0, 0 would be the bottom left, 1, 1 would be the top right.

## <module>#call:ax.set_xlim {lead}
Tweaking display region and labels
