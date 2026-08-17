---
style: plain
---

## <module> {doc}

==========
Color Demo
==========

Matplotlib recognizes the following formats to specify a color:

1) an RGB or RGBA tuple of float values in ``[0, 1]`` (e.g. ``(0.1, 0.2, 0.5)``
   or  ``(0.1, 0.2, 0.5, 0.3)``).  RGBA is short for Red, Green, Blue, Alpha;
2) a hex RGB or RGBA string (e.g., ``'#0F0F0F'`` or ``'#0F0F0F0F'``);
3) a string representation of a float value in ``[0, 1]`` inclusive for gray
   level (e.g., ``'0.5'``);
4) a single letter string, i.e. one of
   ``{'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w'}``;
5) a X11/CSS4 ("html") color name, e.g. ``"blue"``;
6) a name from the `xkcd color survey <https://xkcd.com/color/rgb/>`__,
   prefixed with ``'xkcd:'`` (e.g., ``'xkcd:sky blue'``);
7) a "Cn" color spec, i.e. `'C'` followed by a number, which is an index into
   the default property cycle (``matplotlib.rcParams['axes.prop_cycle']``); the
   indexing is intended to occur at rendering time, and defaults to black if
   the cycle does not include color.
8) one of ``{'tab:blue', 'tab:orange', 'tab:green',
   'tab:red', 'tab:purple', 'tab:brown', 'tab:pink',
   'tab:gray', 'tab:olive', 'tab:cyan'}`` which are the Tableau Colors from the
   'tab10' categorical palette (which is the default color cycle);

For more information on colors in matplotlib see

* the :doc:`/tutorials/colors/colors` tutorial;
* the `matplotlib.colors` API;
* the :doc:`/gallery/color/named_colors` example.


## <module>#assign:fig, ax {lead}
1) RGB tuple:

## <module>#call:ax.set_facecolor {lead}
2) hex string:

## <module>#call:ax.set_title {lead}
3) gray level string:

## <module>#call:ax.set_xlabel {lead}
4) single letter color string

## <module>#call:ax.set_ylabel {lead}
5) a named color:

## <module>#call:ax.plot~1 {lead}
6) a named xkcd color:

## <module>#call:ax.plot~2 {lead}
7) Cn notation:

## <module>#call:ax.tick_params {lead}
8) tab notation:

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
