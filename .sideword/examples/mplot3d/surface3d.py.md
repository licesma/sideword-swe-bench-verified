---
style: plain
---

## <module> {doc}

======================
3D surface (color map)
======================

Demonstrates plotting a 3D surface colored with the coolwarm color map.
The surface is made opaque by using antialiased=False.

Also demonstrates using the LinearLocator and custom formatting for the
z axis tick labels.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## X {lead}
Make data.

## surf {lead}
Plot the surface.

## <module>#call:ax.set_zlim {lead}
Customize the z axis.

## <module>#call:fig.colorbar {lead}
Add a color bar which maps values to colors.
