---
style: numpy
---

## <module> {doc}

Helper classes to adjust the positions of multiple axes at drawing time.


## Divider {doc}

    An Axes positioning class.

    The divider is initialized with lists of horizontal and vertical sizes
    (:mod:`mpl_toolkits.axes_grid1.axes_size`) based on which a given
    rectangular area will be divided.

    The `new_locator` method then creates a callable object
    that can be used as the *axes_locator* of the axes.
    

## Divider.__init__ {doc}

        Parameters
        ----------
        fig : Figure
        pos : tuple of 4 floats
            Position of the rectangle that will be divided.
        horizontal : list of :mod:`~mpl_toolkits.axes_grid1.axes_size`
            Sizes for horizontal division.
        vertical : list of :mod:`~mpl_toolkits.axes_grid1.axes_size`
            Sizes for vertical division.
        aspect : bool
            Whether overall rectangular area is reduced so that the relative
            part of the horizontal and vertical scales have the same scale.
        anchor : (float, float) or {'C', 'SW', 'S', 'SE', 'E', 'NE', 'N', \
'NW', 'W'}
            Placement of the reduced rectangle, when *aspect* is True.
        

## Divider.set_position {doc}

        Set the position of the rectangle.

        Parameters
        ----------
        pos : tuple of 4 floats
            position of the rectangle that will be divided
        

## Divider.get_position {doc}
Return the position of the rectangle.

## Divider.set_anchor {doc}

        Parameters
        ----------
        anchor : (float, float) or {'C', 'SW', 'S', 'SE', 'E', 'NE', 'N', \
'NW', 'W'}
            Either an (*x*, *y*) pair of relative coordinates (0 is left or
            bottom, 1 is right or top), 'C' (center), or a cardinal direction
            ('SW', southwest, is bottom left, etc.).

        See Also
        --------
        .Axes.set_anchor
        

## Divider.get_anchor {doc}
Return the anchor.

## Divider.set_horizontal {doc}

        Parameters
        ----------
        h : list of :mod:`~mpl_toolkits.axes_grid1.axes_size`
            sizes for horizontal division
        

## Divider.get_horizontal {doc}
Return horizontal sizes.

## Divider.set_vertical {doc}

        Parameters
        ----------
        v : list of :mod:`~mpl_toolkits.axes_grid1.axes_size`
            sizes for vertical division
        

## Divider.get_vertical {doc}
Return vertical sizes.

## Divider.set_aspect {doc}

        Parameters
        ----------
        aspect : bool
        

## Divider.get_aspect {doc}
Return aspect.

## Divider._calc_k#assign:rel_sum, abs_sum {lead}
sizes is a (n, 2) array of (rel_size, abs_size); this method finds
the k factor such that sum(rel_size * k + abs_size) == total.

## Divider._calc_offsets#return {lead}
Apply k factors to (n, 2) sizes array of (rel_size, abs_size); return
the resulting cumulative offset positions.

## Divider.locate {doc}

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the cell. When *nx1* is
            None, a single *nx*-th column is specified. Otherwise, the
            location of columns spanning between *nx* to *nx1* (but excluding
            *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        axes
        renderer
        

## Divider.new_locator {doc}

        Return a new `.AxesLocator` for the specified cell.

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise, location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        

## Divider.append_size#if:position == "left"/else {trail}
'top'

## Divider.add_auto_adjustable_area {doc}

        Add auto-adjustable padding around *use_axes* to take their decorations
        (title, labels, ticks, ticklabels) into account during layout.

        Parameters
        ----------
        use_axes : `~matplotlib.axes.Axes` or list of `~matplotlib.axes.Axes`
            The Axes whose decorations are taken into account.
        pad : float, optional
            Additional padding in inches.
        adjust_dirs : list of {"left", "right", "bottom", "top"}, optional
            The sides where padding is added; defaults to all four sides.
        

## AxesLocator {doc}

    A callable object which returns the position and size of a given
    `.AxesDivider` cell.
    

## AxesLocator.__init__ {doc}

        Parameters
        ----------
        axes_divider : `~mpl_toolkits.axes_grid1.axes_divider.AxesDivider`
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise, location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        

## SubplotDivider {doc}

    The Divider class whose rectangle area is specified as a subplot geometry.
    

## SubplotDivider.__init__ {doc}

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`

        *args : tuple (*nrows*, *ncols*, *index*) or int
            The array of subplots in the figure has dimensions ``(nrows,
            ncols)``, and *index* is the index of the subplot being created.
            *index* starts at 1 in the upper left corner and increases to the
            right.

            If *nrows*, *ncols*, and *index* are all single digit numbers, then
            *args* can be passed as a single 3-digit number (e.g. 234 for
            (2, 3, 4)).
        

## SubplotDivider.get_position {doc}
Return the bounds of the subplot box.

## SubplotDivider.get_subplotspec {doc}
Get the SubplotSpec instance.

## SubplotDivider.set_subplotspec {doc}
Set the SubplotSpec instance.

## AxesDivider {doc}

    Divider based on the preexisting axes.
    

## AxesDivider.__init__ {doc}

        Parameters
        ----------
        axes : :class:`~matplotlib.axes.Axes`
        xref
        yref
        

## AxesDivider.new_horizontal {doc}

        Helper method for ``append_axes("left")`` and ``append_axes("right")``.

        See the documentation of `append_axes` for more details.

        :meta private:
        

## AxesDivider.new_vertical {doc}

        Helper method for ``append_axes("top")`` and ``append_axes("bottom")``.

        See the documentation of `append_axes` for more details.

        :meta private:
        

## AxesDivider.append_axes {doc}

        Add a new axes on a given side of the main axes.

        Parameters
        ----------
        position : {"left", "right", "bottom", "top"}
            Where the new axes is positioned relative to the main axes.
        size : :mod:`~mpl_toolkits.axes_grid1.axes_size` or float or str
            The axes width or height.  float or str arguments are interpreted
            as ``axes_size.from_any(size, AxesX(<main_axes>))`` for left or
            right axes, and likewise with ``AxesY`` for bottom or top axes.
        pad : :mod:`~mpl_toolkits.axes_grid1.axes_size` or float or str
            Padding between the axes.  float or str arguments are interpreted
            as for *size*.  Defaults to :rc:`figure.subplot.wspace` times the
            main Axes width (left or right axes) or :rc:`figure.subplot.hspace`
            times the main Axes height (bottom or top axes).
        axes_class : subclass type of `~.axes.Axes`, optional
            The type of the new axes.  Defaults to the type of the main axes.
        **kwargs
            All extra keywords arguments are passed to the created axes.
        

## _locate {lead}
Helper for HBoxDivider/VBoxDivider.
The variable names are written for a horizontal layout, but the calculations
work identically for vertical layouts.

## _locate#assign:n {lead}
Determine the k factors.

## _locate#assign:*karray, height {lead}
A @ K = B: This finds factors {k_0, ..., k_{N-1}, H} so that
  eq_rel_i * k_i + eq_abs_i = H for all i: all axes have the same height
  sum(sm_rel_i * k_i + sm_abs_i) = total_width: fixed total width
(foo_rel_i * k_i + foo_abs_i will end up being the size of foo.)

## _locate#if:height > max_height {trail}
Additionally, upper-bound the height.

## _locate#assign:ox {lead}
Compute the offsets corresponding to these factors.

## HBoxDivider {doc}

    A `.SubplotDivider` for laying out axes horizontally, while ensuring that
    they have equal heights.

    Examples
    --------
    .. plot:: gallery/axes_grid1/demo_axes_hbox_divider.py
    

## HBoxDivider.new_locator {doc}

        Create a new `.AxesLocator` for the specified cell.

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise, location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        

## HBoxDivider.locate#assign:fig_w, fig_h {lead}
docstring inherited

## VBoxDivider {doc}

    A `.SubplotDivider` for laying out axes vertically, while ensuring that
    they have equal widths.
    

## VBoxDivider.new_locator {doc}

        Create a new `.AxesLocator` for the specified cell.

        Parameters
        ----------
        ny, ny1 : int
            Integers specifying the row-position of the
            cell. When *ny1* is None, a single *ny*-th row is
            specified. Otherwise, location of rows spanning between *ny*
            to *ny1* (but excluding *ny1*-th row) is specified.
        

## VBoxDivider.locate#assign:fig_w, fig_h {lead}
docstring inherited

## make_axes_area_auto_adjustable {doc}

    Add auto-adjustable padding around *ax* to take its decorations (title,
    labels, ticks, ticklabels) into account during layout, using
    `.Divider.add_auto_adjustable_area`.

    By default, padding is determined from the decorations of *ax*.
    Pass *use_axes* to consider the decorations of other Axes instead.
    
