---
style: plain
---

## <module> {doc}

=========================
3D surface (checkerboard)
=========================

Demonstrates plotting a 3D surface colored in a checkerboard pattern.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## X {lead}
Make data.

## colortuple {lead}
Create an empty array of strings with the same shape as the meshgrid, and
populate it with two colors in a checkerboard pattern.

## surf {lead}
Plot the surface with face colors taken from the array we made.

## <module>#call:ax.set_zlim {lead}
Customize the z axis.
