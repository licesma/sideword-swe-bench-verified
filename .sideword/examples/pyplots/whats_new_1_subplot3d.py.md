---
style: plain
---

## <module> {doc}

=====================
Whats New 1 Subplot3d
=====================

Create two three-dimensional plots in the same figure.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#import:matplotlib.pyplot {lead}
from matplotlib.ticker import LinearLocator, FixedLocator, FormatStrFormatter

## <module>#call:fig.colorbar {lead}
ax.w_zaxis.set_major_locator(LinearLocator(10))
ax.w_zaxis.set_major_formatter(FormatStrFormatter('%.03f'))

## <module>#import:matplotlib~2 {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
