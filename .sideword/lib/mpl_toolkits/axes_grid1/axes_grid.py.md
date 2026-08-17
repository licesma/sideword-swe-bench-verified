---
style: numpy
---

## _extend_axes_pad#assign:ret {lead}
Check whether a list/tuple/array or scalar has been passed

## _tick_only#call:ax.axis["bottom"].toggle {lead}
[l.set_visible(bottom_off) for l in ax.get_xticklabels()]
[l.set_visible(left_off) for l in ax.get_yticklabels()]
ax.xaxis.label.set_visible(bottom_off)
ax.yaxis.label.set_visible(left_off)

## CbarAxesBase._config_axes {doc}
Make an axes patch and outline.

## CbarAxesBase._config_axes#call:ax.axis[self.orientation].toggle/arg:all {post~1}
for axis in ax.axis.values():
    axis.major_ticks.set_visible(False)
    axis.minor_ticks.set_visible(False)
    axis.major_ticklabels.set_visible(False)
    axis.minor_ticklabels.set_visible(False)
    axis.label.set_visible(False)

## CbarAxesBase._config_axes#call:ax.axis[self.orientation].toggle/arg:all {post~2}
axis = ax.axis[self.orientation]
axis.major_ticks.set_visible(True)
axis.minor_ticks.set_visible(True)

## CbarAxesBase._config_axes#call:ax.axis[self.orientation].toggle/arg:all {post~3}
axis.major_ticklabels.set_size(
   int(axis.major_ticklabels.get_size()*.9))
axis.major_tick_pad = 3

## CbarAxesBase._config_axes#call:ax.axis[self.orientation].toggle/arg:all {post~4}
axis.major_ticklabels.set_visible(b)
axis.minor_ticklabels.set_visible(b)
axis.label.set_visible(b)

## CbarAxesBase.toggle_label#call:axis.toggle/arg:ticklabels {post}
axis.major_ticklabels.set_visible(b)
axis.minor_ticklabels.set_visible(b)
axis.label.set_visible(b)

## Grid {doc}

    A class that creates a grid of Axes. In matplotlib, the axes
    location (and size) is specified in the normalized figure
    coordinates. This may not be ideal for images that needs to be
    displayed with a given aspect ratio.  For example, displaying
    images of a same size with some fixed padding between them cannot
    be easily done in matplotlib. AxesGrid is used in such case.
    

## Grid.__init__#param:label_mode {lead}
aspect=True,

## Grid.__init__ {doc}

        Parameters
        ----------
        fig : `.Figure`
            The parent figure.
        rect : (float, float, float, float) or int
            The axes position, as a ``(left, bottom, width, height)`` tuple or
            as a three-digit subplot position code (e.g., "121").
        direction : {"row", "column"}, default: "row"
        axes_pad : float or (float, float), default: 0.02
            Padding or (horizontal padding, vertical padding) between axes, in
            inches.
        add_all : bool, default: True
        share_all : bool, default: False
        share_x : bool, default: True
        share_y : bool, default: True
        label_mode : {"L", "1", "all"}, default: "L"
            Determines which axes will get tick labels:

            - "L": All axes on the left column get vertical tick labels;
              all axes on the bottom row get horizontal tick labels.
            - "1": Only the bottom left axes is labelled.
            - "all": all axes are labelled.

        axes_class : a type that is a subclass of `matplotlib.axes.Axes`, \
default: None
        

## Grid._column_refax {lead}
reference axes

## Grid._update_locators#for:_ in self._column_refax/if:h {lead}
if h: h.append(Size.Fixed(self._axes_pad))

## Grid._update_locators#for:_ in self._row_refax[::-1]/if:v {lead}
if v: v.append(Size.Fixed(self._axes_pad))

## Grid.__len__ {lead}
Good to propagate __len__ if we have __getitem__

## Grid.get_geometry {doc}

        Return the number of rows and columns of the grid as (nrows, ncols).
        

## Grid.set_axes_pad {doc}

        Set the padding between the axes.

        Parameters
        ----------
        axes_pad : (float, float)
            The padding (horizontal pad, vertical pad) in inches.
        

## Grid.set_axes_pad#assign:self._horiz_pad_size.fixed_size {lead}
These two lines actually differ from ones in _init_axes_pad

## Grid.get_axes_pad {doc}

        Return the axes padding.

        Returns
        -------
        hpad, vpad
            Padding (horizontal pad, vertical pad) in inches.
        

## Grid.set_aspect {doc}
Set the aspect of the SubplotDivider.

## Grid.get_aspect {doc}
Return the aspect of the SubplotDivider.

## Grid.set_label_mode {doc}

        Define which axes have tick labels.

        Parameters
        ----------
        mode : {"L", "1", "all"}
            The label mode:

            - "L": All axes on the left column get vertical tick labels;
              all axes on the bottom row get horizontal tick labels.
            - "1": Only the bottom left axes is labelled.
            - "all": all axes are labelled.
        

## Grid.set_label_mode#if:mode == "all"/elif:mode == "L"/for:ax in self.axes_column[0][:-1] {lead}
left-most axes

## Grid.set_label_mode#if:mode == "all"/elif:mode == "L"/assign:ax {lead}
lower-left axes

## Grid.set_label_mode#if:mode == "all"/elif:mode == "L"/for:col in self.axes_column[1:]/for:ax in col[:-1] {lead}
axes with no labels

## Grid.set_label_mode#if:mode == "all"/elif:mode == "L"/for:col in self.axes_column[1:]/assign:ax {lead}
bottom

## Grid {post}
        from axes_size import AddList

## ImageGrid {lead~1}
        vsize = AddList(self._divider.get_vertical())
        hsize = AddList(self._divider.get_horizontal())

## ImageGrid {lead~2}
        return vsize, hsize

## ImageGrid {doc}

    A class that creates a grid of Axes. In matplotlib, the axes
    location (and size) is specified in the normalized figure
    coordinates. This may not be ideal for images that needs to be
    displayed with a given aspect ratio.  For example, displaying
    images of a same size with some fixed padding between them cannot
    be easily done in matplotlib. ImageGrid is used in such case.
    

## ImageGrid.__init__ {doc}

        Parameters
        ----------
        fig : `.Figure`
            The parent figure.
        rect : (float, float, float, float) or int
            The axes position, as a ``(left, bottom, width, height)`` tuple or
            as a three-digit subplot position code (e.g., "121").
        direction : {"row", "column"}, default: "row"
        axes_pad : float or (float, float), default: 0.02
            Padding or (horizontal padding, vertical padding) between axes, in
            inches.
        add_all : bool, default: True
        share_all : bool, default: False
        aspect : bool, default: True
        label_mode : {"L", "1", "all"}, default: "L"
            Determines which axes will get tick labels:

            - "L": All axes on the left column get vertical tick labels;
              all axes on the bottom row get horizontal tick labels.
            - "1": Only the bottom left axes is labelled.
            - "all": all axes are labelled.

        cbar_mode : {"each", "single", "edge", None }, default: None
        cbar_location : {"left", "right", "bottom", "top"}, default: "right"
        cbar_pad : float, default: None
        cbar_size : size specification (see `.Size.from_any`), default: "5%"
        cbar_set_cax : bool, default: True
            If True, each axes in the grid has a *cax* attribute that is bound
            to associated *cbar_axes*.
        axes_class : a type that is a subclass of `matplotlib.axes.Axes`, \
default: None
        

## ImageGrid.__init__#if:cbar_pad is None/if:cbar_location in ("left", "right") {lead}
horizontal or vertical arrangement?

## ImageGrid._column_refax {lead}
reference axes

## ImageGrid._update_locators#if:self._colorbar_mode == "single" and self._colorbar_location in ('left', 'bottom')/if:self._colorbar_location == "left"/assign:sz {lead}
sz = Size.Fraction(Size.AxesX(self.axes_llc), self._nrows)

## ImageGrid._update_locators#if:self._colorbar_mode == "single" and self._colorbar_location in ('left', 'bottom')/if:self._colorbar_location == "left"/elif:self._colorbar_location == "bottom"/assign:sz {lead}
sz = Size.Fraction(Size.AxesY(self.axes_llc), self._ncols)

## ImageGrid._update_locators#for:col, ax in enumerate(self.axes_row[0])/if:h/call:h.append/arg:self._horiz_pad_size {trail}
Size.Fixed(self._axes_pad))

## ImageGrid._update_locators#for:row, ax in enumerate(self.axes_column[0][::-1])/if:v/call:v.append/arg:self._vert_pad_size {trail}
Size.Fixed(self._axes_pad))

## ImageGrid._update_locators#for:i in range(self.ngrids)/assign:locator {lead}
locator = self._divider.new_locator(nx=4*col,
                                   ny=2*(self._nrows - row - 1))

## ImageGrid._update_locators#if:self._colorbar_mode == "single"/if:self._colorbar_location == "right"/assign:sz {lead}
sz = Size.Fraction(Size.AxesX(self.axes_llc), self._nrows)

## ImageGrid._update_locators#if:self._colorbar_mode == "single"/if:self._colorbar_location == "right"/elif:self._colorbar_location == "top"/assign:sz {lead}
sz = Size.Fraction(Size.AxesY(self.axes_llc), self._ncols)
