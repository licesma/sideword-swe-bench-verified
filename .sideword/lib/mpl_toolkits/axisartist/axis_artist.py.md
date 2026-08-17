---
style: numpy
---

## <module> {doc}

axis_artist.py module provides axis-related artists. They are

* axis line
* tick lines
* tick labels
* axis label
* grid lines

The main artist classes are `AxisArtist` and `GridlinesCollection`. While
`GridlinesCollection` is responsible for drawing grid lines, `AxisArtist`
is responsible for all other artists. `AxisArtist` has attributes that are
associated with each type of artists:

* line: axis line
* major_ticks: major tick lines
* major_ticklabels: major tick labels
* minor_ticks: minor tick lines
* minor_ticklabels: minor tick labels
* label: axis label

Typically, the `AxisArtist` associated with an axes will be accessed with the
*axis* dictionary of the axes, i.e., the `AxisArtist` for the bottom axis is ::

  ax.axis["bottom"]

where *ax* is an instance of `mpl_toolkits.axislines.Axes`.  Thus,
``ax.axis["bottom"].line`` is an artist associated with the axis line, and
``ax.axis["bottom"].major_ticks`` is an artist associated with the major tick
lines.

You can change the colors, fonts, line widths, etc. of these artists
by calling suitable set method. For example, to change the color of the major
ticks of the bottom axis to red, use ::

  ax.axis["bottom"].major_ticks.set_color("r")

However, things like the locations of ticks, and their ticklabels need to be
changed from the side of the grid_helper.

axis_direction
--------------

`AxisArtist`, `AxisLabel`, `TickLabels` have an *axis_direction* attribute,
which adjusts the location, angle, etc.,. The *axis_direction* must be one of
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
Parameter           left   bottom   right  top
=================== ====== ======== ====== ========
ticklabels location left   right    right  left
axislabel location  left   right    right  left
ticklabels angle    90     0        -90    180
axislabel angle     180    0        0      180
ticklabel va        center baseline center baseline
axislabel va        center top      center bottom
ticklabel ha        right  center   right  center
axislabel ha        right  center   right  center
=================== ====== ======== ====== ========

Ticks are by default direct opposite side of the ticklabels. To make ticks to
the same side of the ticklabels, ::

  ax.axis["bottom"].major_ticks.set_ticks_out(True)

The following attributes can be customized (use the ``set_xxx`` methods):

* `Ticks`: ticksize, tick_out
* `TickLabels`: pad
* `AxisLabel`: pad


## <module> {lead}
FIXME :
angles are given in data coordinate - need to convert it to canvas coordinate

## AttributeCopier.get_ref_artist {post}
return self._ref_artist

## Ticks {doc}

    Ticks are derived from Line2D, and note that ticks themselves
    are markers. Thus, you should use set_mec, set_mew, etc.

    To change the tick size (length), you need to use
    set_ticksize. To change the direction of the ticks (ticks are
    in opposite direction of ticklabels by default), use
    set_tick_out(False).
    

## Ticks.set_tick_out {doc}

        set True if tick need to be rotated by 180 degree.
        

## Ticks.get_tick_out {doc}

        Return True if the tick will be rotated by 180 degree.
        

## Ticks.set_ticksize {doc}

        set length of the ticks in points.
        

## Ticks.get_ticksize {doc}

        Return length of the ticks in points.
        

## Ticks.draw#call:self._update/arg:renderer {trail}
update the tick

## LabelBase {doc}

    A base class for AxisLabel and TickLabels. The position and angle
    of the text are calculated by to offset_ref_angle,
    text_ref_angle, and offset_radius attributes.
    

## LabelBase._get_text_ref_angle#if:self._text_follow_ref_angle/else/return {trail}
self.get_ref_angle()

## LabelBase.draw#assign:tr {lead}
save original and adjust some properties

## LabelBase.draw#call:self.set_transform~2 {lead}
restore original properties

## LabelBase.get_window_extent#assign:tr {lead}
save original and adjust some properties

## LabelBase.get_window_extent#call:self.set_transform~2 {lead}
restore original properties

## AxisLabel {doc}

    Axis Label. Derived from Text. The position of the text is updated
    in the fly, so changing text position has no effect. Otherwise, the
    properties can be changed as a normal Text.

    To change the pad between ticklabels and axis label, use set_pad.
    

## AxisLabel.set_pad {doc}

        Set the pad in points. Note that the actual pad will be the
        sum of the internal pad and the external pad (that are set
        automatically by the AxisArtist), and it only set the internal
        pad
        

## AxisLabel.get_pad {doc}

        return pad in points. See set_pad for more details.
        

## AxisLabel._set_external_pad {doc}

        Set external pad IN PIXELS. This is intended to be set by the
        AxisArtist, bot by user..
        

## AxisLabel._get_external_pad {doc}

        Get external pad.
        

## AxisLabel.set_axis_direction {doc}

        Adjust the text angle and text alignment of axis label
        according to the matplotlib convention.


        =====================    ========== ========= ========== ==========
        property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        axislabel angle          180        0         0          180
        axislabel va             center     top       center     bottom
        axislabel ha             right      center    right      center
        =====================    ========== ========= ========== ==========

        Note that the text angles are actually relative to (90 + angle
        of the direction to the ticklabel), which gives 0 for bottom
        axis.

        

## TickLabels {trail}
mtext.Text

## TickLabels {doc}

    Tick Labels. While derived from Text, this single artist draws all
    ticklabels. As in AxisLabel, the position of the text is updated
    in the fly, so changing text position has no effect. Otherwise,
    the properties can be changed as a normal Text. Unlike the
    ticklabels of the mainline matplotlib, properties of single
    ticklabel alone cannot modified.

    To change the pad between ticks and ticklabels, use set_pad.
    

## TickLabels.get_ref_artist {lead}
attribute copier

## TickLabels.set_axis_direction {doc}

        Adjust the text angle and text alignment of ticklabels
        according to the matplotlib convention.

        The *label_direction* must be one of [left, right, bottom, top].

        =====================    ========== ========= ========== ==========
        property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        ticklabels angle         90         0         -90        180
        ticklabel va             center     baseline  center     baseline
        ticklabel ha             right      center    right      center
        =====================    ========== ========= ========== ==========

        Note that the text angles are actually relative to (90 + angle
        of the direction to the ticklabel), which gives 0 for bottom
        axis.
        

## TickLabels._get_ticklabels_offsets {doc}

        Calculates the ticklabel offsets from the tick and their total heights.

        The offset only takes account the offset due to the vertical alignment
        of the ticklabels: if axis direction is bottom and va is 'top', it will
        return 0; if va is 'baseline', it will return (height-descent).
        

## TickLabels._get_ticklabels_offsets#return {lead}
r : offset
pad : total height of the ticklabels. This will be used to
calculate the pad for the axislabel.

## TickLabels.draw#for:(x, y), a, l in self._locs_angles_labels/call:self._set_ref_angle/arg:a {trail}
+ add_angle

## TickLabels.draw#assign:self._axislabel_pad {lead}
the value saved will be used to draw axislabel.

## TickLabels.get_window_extents#for:(x, y), a, l in self._locs_angles_labels/call:self._set_ref_angle/arg:a {trail}
+ add_angle

## TickLabels.get_window_extents#assign:self._axislabel_pad {lead}
the value saved will be used to draw axislabel.

## TickLabels.get_texts_widths_heights_descents {doc}

        return a list of width, height, descent for ticklabels.
        

## GridlinesCollection.__init__ {doc}

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"
        

## AxisArtist {doc}

    An artist which draws axis (a line along which the n-th axes coord
    is constant) line, ticks, ticklabels, and axis label.
    

## AxisArtist.__init__ {doc}

        *axes* : axes
        *helper* : an AxisArtistHelper instance.
        

## AxisArtist.__init__#param:kwargs {post}
axes is also used to follow the axis attribute (tick color, etc).

## AxisArtist._tick_add_angle {lead}
axis direction

## AxisArtist.set_axis_direction {lead}
axis direction

## AxisArtist.set_axis_direction {doc}

        Adjust the direction, text angle, text alignment of
        ticklabels, labels following the matplotlib convention for
        the rectangle axes.

        The *axis_direction* must be one of [left, right, bottom, top].

        =====================    ========== ========= ========== ==========
        property                 left       bottom    right      top
        =====================    ========== ========= ========== ==========
        ticklabels location      "-"        "+"       "+"        "-"
        axislabel location       "-"        "+"       "+"        "-"
        ticklabels angle         90         0         -90        180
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
        

## AxisArtist.set_ticklabel_direction {doc}

        Adjust the direction of the ticklabel.

        Note that the *label_direction*\s '+' and '-' are relative to the
        direction of the increasing coordinate.

        Parameters
        ----------
        tick_direction : {"+", "-"}
        

## AxisArtist.set_axislabel_direction {doc}

        Adjust the direction of the axislabel.

        Note that the *label_direction*\s '+' and '-' are relative to the
        direction of the increasing coordinate.

        Parameters
        ----------
        tick_direction : {"+", "-"}
        

## AxisArtist.get_helper {doc}

        Return axis artist helper instance.
        

## AxisArtist.set_axisline_style {doc}

        Set the axisline style.

        *axisline_style* can be a string with axisline style name with optional
         comma-separated attributes. Alternatively, the attrs can
         be provided as keywords.

         set_axisline_style("->,size=1.5")
         set_axisline_style("->", size=1.5)

        Old attrs simply are forgotten.

        Without argument (or with arrowstyle=None), return
        available styles as a list of strings.
        

## AxisArtist.get_axisline_style {doc}

        return the current axisline style.
        

## AxisArtist._init_line {doc}

        Initialize the *line* artist that is responsible to draw the axis line.
        

## AxisArtist._get_tick_info {doc}

        Returns a pair of:

        - list of locs and angles for ticks
        - list of locs, angles and labels for ticklabels.
        

## AxisArtist._update_ticks#param:self {post}
set extra pad for major and minor ticklabels: use ticksize of
majorticks even for minor ticks. not clear what is best.

## AxisArtist._update_ticks#assign:tick_loc_angle, ticklabel_loc_angle_label~2 {lead}
minor ticks

## AxisArtist._draw_ticks2#param:self {post}
set extra pad for major and minor ticklabels: use ticksize of
majorticks even for minor ticks. not clear what is best.

## AxisArtist._draw_ticks2#assign:tick_loc_angle, ticklabel_loc_angle_label~2 {lead}
minor ticks

## AxisArtist.draw {doc}
Draw the axis lines, tick lines and labels

## AxisArtist.toggle {doc}

        Toggle visibility of ticks, ticklabels, and (axis) label.
        To turn all off, ::

          axis.toggle(all=False)

        To turn all off but ticks on ::

          axis.toggle(all=False, ticks=True)

        To turn all on but (axis) label off ::

          axis.toggle(all=True, label=False))

        
