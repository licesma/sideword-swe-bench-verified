---
style: numpy
---

## <module> {doc}

===============
Matplotlib logo
===============

This example generates the current matplotlib logo.


## get_font_properties#if:'Calibri' in matplotlib.font_manager.findfont('Calibri:bold') {lead}
The original font is Calibri, if that is not installed, we fall back
to Carlito, which is metrically equivalent.

## create_icon_axes {doc}

    Create a polar axes containing the matplotlib radar plot.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to draw into.
    ax_position : (float, float, float, float)
        The position of the created Axes in figure coordinates as
        (x, y, width, height).
    lw_bars : float
        The linewidth of the bars.
    lw_grid : float
        The linewidth of the grid.
    lw_border : float
        The linewidth of the Axes border.
    rgrid : array-like
        Positions of the radial grid.

    Returns
    -------
    ax : matplotlib.axes.Axes
        The created Axes.
    

## create_icon_axes#with:plt.rc_context({'axes.edgecolor': MPL_BLUE, 'axes.linewidth': lw_border})/for:r, bar in zip(radii, bars)/assign:color/item:*cm.jet(r / 10.)[:3]/arg:r / 10. {trail}
color from jet with alpha=0.6

## create_icon_axes#with:plt.rc_context({'axes.edgecolor': MPL_BLUE, 'axes.linewidth': lw_border})/call:ax.add_patch {lead}
the actual visible background - extends a bit beyond the axis

## create_text_axes {doc}
Create an Axes in *fig* that contains 'matplotlib' as Text.

## create_text_axes#assign:angle {trail}
degrees

## make_logo {doc}

    Create a full figure with the Matplotlib logo.

    Parameters
    ----------
    height_px : int
        Height of the figure in pixel.
    lw_bars : float
        The linewidth of the bar border.
    lw_grid : float
        The linewidth of the grid.
    lw_border : float
        The linewidth of icon border.
    rgrid : sequence of float
        The radial grid positions.
    with_text : bool
        Whether to draw only the icon or to include 'matplotlib' as text.
    

## <module>#call:make_logo~1 {lead}
\#############################################################################
A large logo:

## <module>#call:make_logo~2 {lead}
\#############################################################################
A small 32px logo:

## <module>#call:make_logo~3 {lead}
\#############################################################################
A large logo including text, as used on the matplotlib website.
