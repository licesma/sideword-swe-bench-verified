---
style: numpy
---

## <module> {doc}

The :mod:`.axis_artist` module implements custom artists to draw axis elements
(axis lines and labels, tick lines and labels, grid lines).

Axis lines and labels and tick lines and labels are managed by the `AxisArtist`
class; grid lines are managed by the `GridlinesCollection` class.

There is one `AxisArtist` per Axis; it can be accessed through
the ``axis`` dictionary of the parent Axes (which should be a
`mpl_toolkits.axislines.Axes`), e.g. ``ax.axis["bottom"]``.

Children of the AxisArtist are accessed as attributes: ``.line`` and ``.label``
for the axis line and label, ``.major_ticks``, ``.major_ticklabels``,
``.minor_ticks``, ``.minor_ticklabels`` for the tick lines and labels (e.g.
``ax.axis["bottom"].line``).

Children properties (colors, fonts, line widths, etc.) can be set using
setters, e.g. ::

  # Make the major ticks of the bottom axis red.
  ax.axis["bottom"].major_ticks.set_color("red")

However, things like the locations of ticks, and their ticklabels need to be
changed from the side of the grid_helper.

axis_direction
--------------

`AxisArtist`, `AxisLabel`, `TickLabels` have an *axis_direction* attribute,
which adjusts the location, angle, etc. The *axis_direction* must be one of
"left", "right", "bottom", "top", and follows the Matplotlib convention for
rectangular axis.

For example, for the *bottom* axis (the left and right is relative to the
direction of the increasing coordinate),

* ticklabels and axislabel are on the right
* ticklabels and axislabel have text angle of 0
* ticklabels are baseline, center-aligned
* axislabel is top, center-aligned

The text angles are actually relative to (90 + angle of the direction to the
ticklabel), which gives 0 for bottom axis.

=================== ====== ======== ====== ========
Property            left   bottom   right  top
=================== ====== ======== ====== ========
ticklabel location  left   right    right  left
axislabel location  left   right    right  left
ticklabel angle     90     0        -90    180
axislabel angle     180    0        0      180
ticklabel va        center baseline center baseline
axislabel va        center top      center bottom
ticklabel ha        right  center   right  center
axislabel ha        right  center   right  center
=================== ====== ======== ====== ========

Ticks are by default direct opposite side of the ticklabels. To make ticks to
the same side of the ticklabels, ::

  ax.axis["bottom"].major_ticks.set_tick_out(True)

The following attributes can be customized (use the ``set_xxx`` methods):

* `Ticks`: ticksize, tick_out
* `TickLabels`: pad
* `AxisLabel`: pad


## <module> {lead}
FIXME :
angles are given in data coordinate - need to convert it to canvas coordinate

## AttributeCopier.get_ref_artist {doc}

        Return the underlying artist that actually defines some properties
        (e.g., color) of this artist.
        

## Ticks {doc}

    Ticks are derived from `.Line2D`, and note that ticks themselves
    are markers. Thus, you should use set_mec, set_mew, etc.

    To change the tick size (length), you need to use
    `set_ticksize`. To change the direction of the ticks (ticks are
    in opposite direction of ticklabels by default), use
    ``set_tick_out(False)``
    

## Ticks.get_ref_artist#return {lead}
docstring inherited

## Ticks.set_color#if:not cbook._str_equal(color, "auto") {lead}
docstring inherited
Unlike the base Line2D.set_color, this also supports "auto".

## Ticks.set_tick_out {doc}
Set whether ticks are drawn inside or outside the axes.

## Ticks.get_tick_out {doc}
Return whether ticks are drawn inside or outside the axes.

## Ticks.set_ticksize {doc}
Set length of the ticks in points.

## Ticks.get_ticksize {doc}
Return length of the ticks in points.

## LabelBase {doc}

    A base class for `.AxisLabel` and `.TickLabels`. The position and
    angle of the text are calculated by the offset_ref_angle,
    text_ref_angle, and offset_radius attributes.
    

## LabelBase.draw#assign:tr {lead}
save original and adjust some properties

## LabelBase.draw#call:self.set_transform~2 {lead}
restore original properties

## LabelBase.get_window_extent#assign:tr {lead}
save original and adjust some properties

## LabelBase.get_window_extent#call:self.set_transform~2 {lead}
restore original properties

## AxisLabel {doc}

    Axis label. Derived from `.Text`. The position of the text is updated
    in the fly, so changing text position has no effect. Otherwise, the
    properties can be changed as a normal `.Text`.

    To change the pad between tick labels and axis label, use `set_pad`.
    

## AxisLabel._external_pad {trail}
in pixels

## AxisLabel.set_pad {doc}

        Set the internal pad in points.

        The actual pad will be the sum of the internal pad and the
        external pad (the latter is set automatically by the `.AxisArtist`).

        Parameters
        ----------
        pad : float
            The internal pad in points.
        

## AxisLabel.get_pad {doc}

        Return the internal pad in points.

        See `.set_pad` for more details.
        

## AxisLabel.get_ref_artist#return {lead}
docstring inherited

## AxisLabel.get_text#assign:t {lead}
docstring inherited

## AxisLabel.set_default_alignment {doc}

        Set the default alignment. See `set_axis_direction` for details.

        Parameters
        ----------
        d : {"left", "bottom", "right", "top"}
        

## AxisLabel.set_default_angle {doc}

        Set the default angle. See `set_axis_direction` for details.

        Parameters
        ----------
        d : {"left", "bottom", "right", "top"}
        

## AxisLabel.set_axis_direction {doc}

        Adjust the text angle and text alignment of axis label
        according to the matplotlib convention.

        =====================    ========== ========= ========== ==========
        Property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        axislabel angle          180        0         0          180
        axislabel va             center     top       center     bottom
        axislabel ha             right      center    right      center
        =====================    ========== ========= ========== ==========

        Note that the text angles are actually relative to (90 + angle
        of the direction to the ticklabel), which gives 0 for bottom
        axis.

        Parameters
        ----------
        d : {"left", "bottom", "right", "top"}
        

## TickLabels {trail}
mtext.Text

## TickLabels {doc}

    Tick labels. While derived from `.Text`, this single artist draws all
    ticklabels. As in `.AxisLabel`, the position of the text is updated
    in the fly, so changing text position has no effect. Otherwise,
    the properties can be changed as a normal `.Text`. Unlike the
    ticklabels of the mainline Matplotlib, properties of a single
    ticklabel alone cannot be modified.

    To change the pad between ticks and ticklabels, use `~.AxisLabel.set_pad`.
    

## TickLabels.get_ref_artist#return {lead}
docstring inherited

## TickLabels.set_axis_direction {doc}

        Adjust the text angle and text alignment of ticklabels
        according to the Matplotlib convention.

        The *label_direction* must be one of [left, right, bottom, top].

        =====================    ========== ========= ========== ==========
        Property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        ticklabel angle          90         0         -90        180
        ticklabel va             center     baseline  center     baseline
        ticklabel ha             right      center    right      center
        =====================    ========== ========= ========== ==========

        Note that the text angles are actually relative to (90 + angle
        of the direction to the ticklabel), which gives 0 for bottom
        axis.

        Parameters
        ----------
        label_direction : {"left", "bottom", "right", "top"}

        

## TickLabels._get_ticklabels_offsets {doc}

        Calculate the ticklabel offsets from the tick and their total heights.

        The offset only takes account the offset due to the vertical alignment
        of the ticklabels: if axis direction is bottom and va is 'top', it will
        return 0; if va is 'baseline', it will return (height-descent).
        

## TickLabels._get_ticklabels_offsets#return {lead}
r : offset
pad : total height of the ticklabels. This will be used to
calculate the pad for the axislabel.

## TickLabels.draw#assign:self._axislabel_pad {lead}
the value saved will be used to draw axislabel.

## TickLabels.get_window_extents#assign:self._axislabel_pad {lead}
the value saved will be used to draw axislabel.

## TickLabels.get_texts_widths_heights_descents {doc}

        Return a list of ``(width, height, descent)`` tuples for ticklabels.

        Empty labels are left out.
        

## GridlinesCollection.__init__ {doc}

        Collection of grid lines.

        Parameters
        ----------
        which : {"major", "minor"}
           Which grid to consider.
        axis : {"both", "x", "y"}
           Which axis to consider.
        *args, **kwargs :
           Passed to `.LineCollection`.
        

## GridlinesCollection.set_which {doc}

        Select major or minor grid lines.

        Parameters
        ----------
        which : {"major", "minor"}
        

## GridlinesCollection.set_axis {doc}

        Select axis.

        Parameters
        ----------
        axis : {"both", "x", "y"}
        

## GridlinesCollection.set_grid_helper {doc}

        Set grid helper.

        Parameters
        ----------
        grid_helper : `.GridHelperBase` subclass
        

## AxisArtist {doc}

    An artist which draws axis (a line along which the n-th axes coord
    is constant) line, ticks, tick labels, and axis label.
    

## AxisArtist.__init__ {doc}

        Parameters
        ----------
        axes : `mpl_toolkits.axisartist.axislines.Axes`
        helper : `~mpl_toolkits.axisartist.axislines.AxisArtistHelper`
        

## AxisArtist.__init__#param:kwargs {post}
axes is also used to follow the axis attribute (tick color, etc).

## AxisArtist.offset_transform#arg:Affine2D().scale(1 / 72) + self.axes.figure.dpi_scale_trans {lead}
points to inches.

## AxisArtist._ticklabel_add_angle {lead}
axis direction

## AxisArtist.set_axis_direction {lead}
axis direction

## AxisArtist.set_axis_direction {doc}

        Adjust the direction, text angle, and text alignment of tick labels
        and axis labels following the Matplotlib convention for the rectangle
        axes.

        The *axis_direction* must be one of [left, right, bottom, top].

        =====================    ========== ========= ========== ==========
        Property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        ticklabel direction      "-"        "+"       "+"        "-"
        axislabel direction      "-"        "+"       "+"        "-"
        ticklabel angle          90         0         -90        180
        ticklabel va             center     baseline  center     baseline
        ticklabel ha             right      center    right      center
        axislabel angle          180        0         0          180
        axislabel va             center     top       center     bottom
        axislabel ha             right      center    right      center
        =====================    ========== ========= ========== ==========

        Note that the direction "+" and "-" are relative to the direction of
        the increasing coordinate. Also, the text angles are actually
        relative to (90 + angle of the direction to the ticklabel),
        which gives 0 for bottom axis.

        Parameters
        ----------
        axis_direction : {"left", "bottom", "right", "top"}
        

## AxisArtist.set_ticklabel_direction {doc}

        Adjust the direction of the tick labels.

        Note that the *tick_direction*\s '+' and '-' are relative to the
        direction of the increasing coordinate.

        Parameters
        ----------
        tick_direction : {"+", "-"}
        

## AxisArtist.set_axislabel_direction {doc}

        Adjust the direction of the axis label.

        Note that the *label_direction*\s '+' and '-' are relative to the
        direction of the increasing coordinate.

        Parameters
        ----------
        label_direction : {"+", "-"}
        

## AxisArtist.get_helper {doc}

        Return axis artist helper instance.
        

## AxisArtist.get_axisline_style {doc}
Return the current axisline style.

## AxisArtist._init_line {doc}

        Initialize the *line* artist that is responsible to draw the axis line.
        

## AxisArtist._get_tick_info {doc}

        Return a pair of:

        - list of locs and angles for ticks
        - list of locs, angles and labels for ticklabels.
        

## AxisArtist._update_ticks#param:self {post}
set extra pad for major and minor ticklabels: use ticksize of
majorticks even for minor ticks. not clear what is best.

## AxisArtist.set_label#call:self.label.set_text {lead}
docstring inherited

## AxisArtist.draw#if:not self.get_visible() {lead}
docstring inherited

## AxisArtist.toggle {doc}

        Toggle visibility of ticks, ticklabels, and (axis) label.
        To turn all off, ::

          axis.toggle(all=False)

        To turn all off but ticks on ::

          axis.toggle(all=False, ticks=True)

        To turn all on but (axis) label off ::

          axis.toggle(all=True, label=False)

        
