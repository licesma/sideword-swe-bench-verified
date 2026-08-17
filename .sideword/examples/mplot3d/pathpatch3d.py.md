---
style: plain
---

## <module> {doc}

============================
Draw flat objects in 3D plot
============================

Demonstrate using pathpatch_2d_to_3d to 'draw' shapes and text on a 3D plot.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## text3d {doc}

    Plots the string 's' on the axes 'ax', with position 'xyz', size 'size',
    and rotation angle 'angle'.  'zdir' gives the axis which is to be treated
    as the third dimension.  usetex is a boolean indicating whether the string
    should be interpreted as latex or not.  Any additional keyword arguments
    are passed on to transform_path.

    Note: zdir affects the interpretation of xyz.
    

## p {lead}
Draw a circle on the x=0 'wall'

## <module>#call:text3d~1 {lead}
Manually label the axes

## <module>#call:text3d~4 {lead}
Write a Latex formula on the z=0 'floor'
