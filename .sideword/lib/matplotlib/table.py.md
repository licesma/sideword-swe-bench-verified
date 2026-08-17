---
style: numpy
---

## <module> {lead}
Original code by:
   John Gill <jng@europe.renre.com>
   Copyright 2004 John Gill and John Hunter

Subsequent changes:
   The Matplotlib development team
   Copyright The Matplotlib development team

## <module> {doc}

Tables drawing.

.. note::
    The table implementation in Matplotlib is lightly maintained. For a more
    featureful table implementation, you may wish to try `blume
    <https://github.com/swfiua/blume>`_.

Use the factory function `~matplotlib.table.table` to create a ready-made
table from texts. If you need more control, use the `.Table` class and its
methods.

The table consists of a grid of cells, which are indexed by (row, column).
The cell (0, 0) is positioned at the top left.

Thanks to John Gill for providing the class and table.


## Cell {doc}

    A cell is a `.Rectangle` with some associated `.Text`.

    As a user, you'll most likely not creates cells yourself. Instead, you
    should use either the `~matplotlib.table.table` factory function or
    `.Table.add_cell`.
    

## Cell._edge_aliases#key:closed {trail}
default

## Cell.__init__ {doc}

        Parameters
        ----------
        xy : 2-tuple
            The position of the bottom left corner of the cell.
        width : float
            The cell width.
        height : float
            The cell height.
        edgecolor : color
            The color of the cell border.
        facecolor : color
            The cell facecolor.
        fill : bool
            Whether the cell background is filled.
        text : str
            The cell text.
        loc : {'left', 'center', 'right'}, default: 'right'
            The alignment of the text within the cell.
        fontproperties : dict
            A dict defining the font properties of the text. Supported keys and
            values are the keyword arguments accepted by `.FontProperties`.
        visible_edges : str, default: 'closed'
            The cell edges to be drawn with a line: a substring of 'BRTL'
            (bottom, right, top, left), or one of 'open' (no edges drawn),
            'closed' (all edges drawn), 'horizontal' (bottom and top),
            'vertical' (right and left).
        

## Cell.__init__#call:super().__init__ {lead}
Call base

## Cell.__init__#if:loc is None {lead}
Create text object

## Cell.stale {lead}
the text does not get the transform!

## Cell.get_text {doc}
Return the cell `.Text` instance.

## Cell.set_fontsize {doc}
Set the text fontsize.

## Cell.get_fontsize {doc}
Return the cell fontsize.

## Cell.auto_set_font_size {doc}
Shrink font size until the text fits into the cell width.

## Cell.draw#call:super().draw {lead}
draw the rectangle

## Cell.draw#call:self._set_text_position {lead}
position the text

## Cell._set_text_position {doc}
Set text up so it is drawn in the right place.

## Cell._set_text_position#assign:y {lead}
center vertically

## Cell._set_text_position#assign:loc {lead}
position horizontally

## Cell._set_text_position#if:loc == 'center'/else {trail}
right.

## Cell.get_text_bounds {doc}

        Return the text bounds as *(x, y, width, height)* in table coordinates.
        

## Cell.get_required_width {doc}
Return the minimal required width for the cell.

## Cell.set_text_props {doc}

        Update the text properties.

        Valid keyword arguments are:

        %(Text:kwdoc)s
        

## Cell.visible_edges~1 {doc}

        The cell edges to be drawn with a line.

        Reading this property returns a substring of 'BRTL' (bottom, right,
        top, left').

        When setting this property, you can use a substring of 'BRTL' or one
        of {'open', 'closed', 'horizontal', 'vertical'}.
        

## Cell.get_path {doc}
Return a `.Path` for the `.visible_edges`.

## Cell.get_path#if:Path.MOVETO not in codes[1:] {trail}
All sides are visible

## CustomCell {trail}
Backcompat. alias.

## Table {doc}

    A table of cells.

    The table consists of a grid of cells, which are indexed by (row, column).

    For a simple table, you'll have a full grid of cells with indices from
    (0, 0) to (num_rows-1, num_cols-1), in which the cell (0, 0) is positioned
    at the top left. However, you can also add cells with negative indices.
    You don't have to add a cell to every grid position, so you can create
    tables that have holes.

    *Note*: You'll usually not create an empty table from scratch. Instead use
    `~matplotlib.table.table` to create a table from data.
    

## Table.codes#key:upper right {trail}
default

## Table.__init__ {doc}

        Parameters
        ----------
        ax : `matplotlib.axes.Axes`
            The `~.axes.Axes` to plot the table into.
        loc : str
            The position of the cell with respect to *ax*. This must be one of
            the `~.Table.codes`.
        bbox : `.Bbox` or [xmin, ymin, width, height], optional
            A bounding box to draw the table into. If this is not *None*, this
            overrides *loc*.

        Other Parameters
        ----------------
        **kwargs
            `.Artist` properties.
        

## Table.__init__#call:ax._unstale_viewLim {lead}
use axes coords

## Table.add_cell {doc}

        Create a cell and add it to the table.

        Parameters
        ----------
        row : int
            Row index.
        col : int
            Column index.
        *args, **kwargs
            All other parameters are passed on to `Cell`.

        Returns
        -------
        `.Cell`
            The created cell.

        

## Table.__setitem__ {doc}

        Set a custom cell in a given position.
        

## Table.__getitem__ {doc}
Retrieve a custom cell from a given position.

## Table.edges~1 {doc}

        The default value of `~.Cell.visible_edges` for newly added
        cells using `.add_cell`.

        Notes
        -----
        This setting does currently only affect newly created cells using
        `.add_cell`.

        To change existing cells, you have to set their edges explicitly::

            for c in tab.get_celld().values():
                c.visible_edges = 'horizontal'

        

## Table.draw#param:self {post}
docstring inherited

## Table.draw#if:renderer is None~1 {lead}
Need a renderer to do hit tests on mouseevent; assume the last one
will do

## Table._get_grid_bbox {doc}

        Get a bbox, in axes coordinates for the cells.

        Only include those in the range (0, 0) to (maxRow, maxCol).
        

## Table.contains#assign:inside, info {lead}
docstring inherited

## Table.contains#assign:renderer {lead}
TODO: Return index of the cell containing the cursor so that the user
doesn't have to bind to each one individually.

## Table.get_children {doc}
Return the Artists contained by the table.

## Table.get_window_extent#if:renderer is None {lead}
docstring inherited

## Table._do_cell_alignment {doc}

        Calculate row heights and column widths; position cells accordingly.
        

## Table._do_cell_alignment#assign:widths {lead}
Calculate row/column widths

## Table._do_cell_alignment#assign:xpos {lead}
work out left position for each column

## Table._do_cell_alignment#for:(row, col), cell in self._cells.items()~2 {lead}
set cell positions

## Table.auto_set_column_width {doc}

        Automatically set the widths of given columns to optimal sizes.

        Parameters
        ----------
        col : int or sequence of ints
            The indices of the columns to auto-scale.
        

## Table.auto_set_column_width#try {lead}
check for col possibility on iteration

## Table._auto_set_column_width {doc}
Automatically set width for column.

## Table.auto_set_font_size {doc}
Automatically set font size.

## Table._auto_set_font_size#for:key, cell in self._cells.items()/if:key[1] in self._autoColumns {lead}
ignore auto-sized columns

## Table._auto_set_font_size#for:cell in self._cells.values() {lead}
now set all fontsizes equal

## Table.scale {doc}
Scale column widths by *xscale* and row heights by *yscale*.

## Table._offset {doc}
Move all the artists by ox, oy (axes coords).

## Table._update_positions#param:self {post}
called from renderer to allow more precise estimates of
widths and heights with get_window_extent

## Table._update_positions#for:col in self._autoColumns {lead}
Do any auto width setting

## Table._update_positions#call:self._do_cell_alignment {lead}
Align all the cells

## Table._update_positions#if:self._bbox is not None/if:isinstance(self._bbox, Bbox) {lead}
Position according to bbox

## Table._update_positions#if:self._bbox is not None/else/assign:(BEST, UR, UL, LL, LR, CL, CR, LC, UC, C, TR, TL, BL, BR, R, L, T, B) {lead}
Position using loc

## Table._update_positions#if:self._bbox is not None/else/assign:ox {lead}
defaults for center

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (UL, LL, CL) {trail}
left

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (BEST, UR, LR, R, CR) {trail}
right

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (BEST, UR, UL, UC) {trail}
upper

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (LL, LR, LC) {trail}
lower

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (LC, UC, C) {trail}
center x

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (CL, CR, C) {trail}
center y

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (TL, BL, L) {trail}
out left

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (TR, BR, R) {trail}
out right

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (TR, TL, T) {trail}
out top

## Table._update_positions#if:self._bbox is not None/else/if:self._loc in (BL, BR, B) {trail}
out bottom

## Table.get_celld {doc}

        Return a dict of cells in the table mapping *(row, column)* to
        `.Cell`\s.

        Notes
        -----
        You can also directly index into the Table object to access individual
        cells::

            cell = table[row, col]

        

## table {doc}

    Add a table to an `~.axes.Axes`.

    At least one of *cellText* or *cellColours* must be specified. These
    parameters must be 2D lists, in which the outer lists define the rows and
    the inner list define the column values per row. Each row must have the
    same number of elements.

    The table can optionally have row and column headers, which are configured
    using *rowLabels*, *rowColours*, *rowLoc* and *colLabels*, *colColours*,
    *colLoc* respectively.

    For finer grained control over tables, use the `.Table` class and add it to
    the axes with `.Axes.add_table`.

    Parameters
    ----------
    cellText : 2D list of str, optional
        The texts to place into the table cells.

        *Note*: Line breaks in the strings are currently not accounted for and
        will result in the text exceeding the cell boundaries.

    cellColours : 2D list of colors, optional
        The background colors of the cells.

    cellLoc : {'left', 'center', 'right'}, default: 'right'
        The alignment of the text within the cells.

    colWidths : list of float, optional
        The column widths in units of the axes. If not given, all columns will
        have a width of *1 / ncols*.

    rowLabels : list of str, optional
        The text of the row header cells.

    rowColours : list of colors, optional
        The colors of the row header cells.

    rowLoc : {'left', 'center', 'right'}, default: 'left'
        The text alignment of the row header cells.

    colLabels : list of str, optional
        The text of the column header cells.

    colColours : list of colors, optional
        The colors of the column header cells.

    colLoc : {'left', 'center', 'right'}, default: 'left'
        The text alignment of the column header cells.

    loc : str, optional
        The position of the cell with respect to *ax*. This must be one of
        the `~.Table.codes`.

    bbox : `.Bbox` or [xmin, ymin, width, height], optional
        A bounding box to draw the table into. If this is not *None*, this
        overrides *loc*.

    edges : substring of 'BRTL' or {'open', 'closed', 'horizontal', 'vertical'}
        The cell edges to be drawn with a line. See also
        `~.Cell.visible_edges`.

    Returns
    -------
    `~matplotlib.table.Table`
        The created table.

    Other Parameters
    ----------------
    **kwargs
        `.Table` properties.

    %(Table:kwdoc)s
    

## table#if:cellText is None {lead}
Check we have some cellText

## table#if:cellText is None/assign:rows {lead}
assume just colours are needed

## table#if:colWidths is None {lead}
Set colwidths if not given

## table#assign:rowLabelWidth {lead}
Fill in missing information for column
and row labels

## table#assign:offset {lead}
If we have column labels, need to shift
the text and colour arrays down 1 row

## table#if:cellColours is None {lead}
Set up cell colours if not given

## table#assign:table {lead}
Now create the table

## table#for:row in range(rows) {lead}
Add the cells

## table#if:colLabels is not None {lead}
Do column labels

## table#if:rowLabels is not None~2 {lead}
Do row labels
