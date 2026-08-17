---
style: plain
---

## <module> {doc}
Matplotlib 3D plotting example

Demonstrates plotting with matplotlib.


## mplot3d {doc}

    Plot a 3d function using matplotlib/Tk.
    

## mplot3d#assign:p3 {lead}
Try newer version first

## mplot3d#call:ax.plot_wireframe {lead}
ax.plot_surface(x, y, z, rstride=2, cstride=2)

## main#call:mplot3d/arg:(x, -10.0, 10.0, 20)/item:x {post}
mplot3d(x**2+y**2, (x, -10.0, 10.0, 20), (y, -10.0, 10.0, 20))
mplot3d(sin(x)+sin(y), (x, -3.14, 3.14, 10), (y, -3.14, 3.14, 10))
