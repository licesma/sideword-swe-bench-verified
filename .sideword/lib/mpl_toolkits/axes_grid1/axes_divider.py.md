---
style: numpy
---

## <module> {doc}

The axes_divider module provides helper classes to adjust the positions of
multiple axes at drawing time.

 Divider: this is the class that is used to calculate the axes
    position. It divides the given rectangular area into several sub
    rectangles. You initialize the divider by setting the horizontal
    and vertical lists of sizes that the division will be based on. You
    then use the new_locator method, whose return value is a callable
    object that can be used to set the axes_locator of the axes.


## Divider {doc}

    This class calculates the axes position. It
    divides the given rectangular area into several
    sub-rectangles. You initialize the divider by setting the
    horizontal and vertical lists of sizes
    (:mod:`mpl_toolkits.axes_grid.axes_size`) that the division will
    be based on. You then use the new_locator method to create a
    callable object that can be used as the axes_locator of the
    axes.
    

## Divider.__init__ {doc}

        Parameters
        ----------
        fig : Figure
        pos : tuple of 4 floats
            position of the rectangle that will be divided
        horizontal : list of :mod:`~mpl_toolkits.axes_grid.axes_size`
            sizes for horizontal division
        vertical : list of :mod:`~mpl_toolkits.axes_grid.axes_size`
            sizes for vertical division
        aspect : bool
            if True, the overall rectangular area is reduced
            so that the relative part of the horizontal and
            vertical scales have the same scale.
        anchor : {'C', 'SW', 'S', 'SE', 'E', 'NE', 'N', 'NW', 'W'}
            placement of the reduced rectangle when *aspect* is True
        

## Divider._calc_offsets#for:_rs, _as in l {lead}
for s in l:

## Divider._calc_offsets#for:_rs, _as in l/call:offsets.append {lead}
_rs, _as = s.get_size(renderer)

## Divider.set_position {doc}

        set the position of the rectangle.

        Parameters
        ----------
        pos : tuple of 4 floats
            position of the rectangle that will be divided
        

## Divider.get_position {doc}
return the position of the rectangle.

## Divider.set_anchor {doc}

        Parameters
        ----------
        anchor : {'C', 'SW', 'S', 'SE', 'E', 'NE', 'N', 'NW', 'W'}
            anchor position

          =====  ============
          value  description
          =====  ============
          'C'    Center
          'SW'   bottom left
          'S'    bottom
          'SE'   bottom right
          'E'    right
          'NE'   top right
          'N'    top
          'NW'   top left
          'W'    left
          =====  ============

        

## Divider.get_anchor {doc}
return the anchor

## Divider.set_horizontal {doc}

        Parameters
        ----------
        h : list of :mod:`~mpl_toolkits.axes_grid.axes_size`
            sizes for horizontal division
        

## Divider.get_horizontal {doc}
return horizontal sizes

## Divider.set_vertical {doc}

        Parameters
        ----------
        v : list of :mod:`~mpl_toolkits.axes_grid.axes_size`
            sizes for vertical division
        

## Divider.get_vertical {doc}
return vertical sizes

## Divider.set_aspect {doc}

        Parameters
        ----------
        aspect : bool
        

## Divider.get_aspect {doc}
return aspect

## Divider.locate {doc}

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        axes
        renderer
        

## Divider.new_locator {doc}

        Returns a new locator
        (:class:`mpl_toolkits.axes_grid.axes_divider.AxesLocator`) for
        specified cell.

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        

## Divider.add_auto_adjustable_area#for:d in adjust_dirs/assign:padded_size/arg:size {trail}
pad in inch

## AxesLocator {doc}

    A simple callable object, initialized with AxesDivider class,
    returns the position and size of the given cell.
    

## AxesLocator.__init__ {doc}

        Parameters
        ----------
        axes_divider : AxesDivider
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        

## SubplotDivider {doc}

    The Divider class whose rectangle area is specified as a subplot geometry.
    

## SubplotDivider.__init__ {doc}

        Parameters
        ----------
        fig : :class:`matplotlib.figure.Figure`
        *args : tuple (*numRows*, *numCols*, *plotNum*)
            The array of subplots in the figure has dimensions *numRows*,
            *numCols*, and *plotNum* is the number of the subplot
            being created.  *plotNum* starts at 1 in the upper left
            corner and increases to the right.

            If *numRows* <= *numCols* <= *plotNum* < 10, *args* can be the
            decimal integer *numRows* * 100 + *numCols* * 10 + *plotNum*.
        

## SubplotDivider.__init__#if:len(args) == 1/if:isinstance(args[0], SubplotSpec)/else/assign:self._subplotspec/arg:rows {post}
num - 1 for converting from MATLAB to python indexing

## SubplotDivider.__init__#if:len(args) == 1/elif:len(args) == 3/if:isinstance(num, tuple) and len(num) == 2/else/assign:self._subplotspec/arg:rows {post}
num - 1 for converting from MATLAB to python indexing

## SubplotDivider.__init__#call:self.update_params {lead~1}
total = rows*cols
num -= 1    # convert from matlab to python indexing
            # i.e., num in range(0,total)
if num >= total:
    raise ValueError( 'Subplot number exceeds total subplots')
self._rows = rows
self._cols = cols
self._num = num

## SubplotDivider.__init__#call:self.update_params {lead~2}
self.update_params()

## SubplotDivider.__init__#call:self.update_params {lead~3}
sets self.fixbox

## SubplotDivider.get_position {doc}
return the bounds of the subplot box

## SubplotDivider.get_position#call:self.update_params {trail}
update self.figbox

## SubplotDivider.update_params {lead~1}
def update_params(self):
    'update the subplot position from fig.subplotpars'

## SubplotDivider.update_params {lead~2}
    rows = self._rows
    cols = self._cols
    num = self._num

## SubplotDivider.update_params {lead~3}
    pars = self.figure.subplotpars
    left = pars.left
    right = pars.right
    bottom = pars.bottom
    top = pars.top
    wspace = pars.wspace
    hspace = pars.hspace
    totWidth = right-left
    totHeight = top-bottom

## SubplotDivider.update_params {lead~4}
    figH = totHeight/(rows + hspace*(rows-1))
    sepH = hspace*figH

## SubplotDivider.update_params {lead~5}
    figW = totWidth/(cols + wspace*(cols-1))
    sepW = wspace*figW

## SubplotDivider.update_params {lead~6}
    rowNum, colNum =  divmod(num, cols)

## SubplotDivider.update_params {lead~7}
    figBottom = top - (rowNum+1)*figH - rowNum*sepH
    figLeft = left + colNum*(figW + sepW)

## SubplotDivider.update_params {lead~8}
    self.figbox = mtransforms.Bbox.from_bounds(figLeft, figBottom,
                                               figW, figH)

## SubplotDivider.update_params {doc}
update the subplot position from fig.subplotpars

## SubplotDivider.get_geometry {doc}
get the subplot geometry, e.g., 2,2,3

## SubplotDivider.get_geometry#return/item:rows {trail}
for compatibility

## SubplotDivider.change_geometry {lead}
COVERAGE NOTE: Never used internally or from examples

## SubplotDivider.change_geometry {doc}
change subplot geometry, e.g., from 1,1,1 to 2,2,3

## SubplotDivider.get_subplotspec {doc}
get the SubplotSpec instance

## SubplotDivider.set_subplotspec {doc}
set the SubplotSpec instance

## AxesDivider {doc}

    Divider based on the pre-existing axes.
    

## AxesDivider.__init__ {doc}

        Parameters
        ----------
        axes : :class:`~matplotlib.axes.Axes`
        xref
        yref
        

## AxesDivider.new_horizontal {doc}

        Add a new axes on the right (or left) side of the main axes.

        Parameters
        ----------
        size : :mod:`~mpl_toolkits.axes_grid.axes_size` or float or string
            A width of the axes. If float or string is given, *from_any*
            function is used to create the size, with *ref_size* set to AxesX
            instance of the current axes.
        pad : :mod:`~mpl_toolkits.axes_grid.axes_size` or float or string
            Pad between the axes. It takes same argument as *size*.
        pack_start : bool
            If False, the new axes is appended at the end
            of the list, i.e., it became the right-most axes. If True, it is
            inserted at the start of the list, and becomes the left-most axes.
        kwargs
            All extra keywords arguments are passed to the created axes.
            If *axes_class* is given, the new axes will be created as an
            instance of the given class. Otherwise, the same class of the
            main axes will be used.
        

## AxesDivider.new_vertical {doc}

        Add a new axes on the top (or bottom) side of the main axes.

        Parameters
        ----------
        size : :mod:`~mpl_toolkits.axes_grid.axes_size` or float or string
            A height of the axes. If float or string is given, *from_any*
            function is used to create the size, with *ref_size* set to AxesX
            instance of the current axes.
        pad : :mod:`~mpl_toolkits.axes_grid.axes_size` or float or string
            Pad between the axes. It takes same argument as *size*.
        pack_start : bool
            If False, the new axes is appended at the end
            of the list, i.e., it became the right-most axes. If True, it is
            inserted at the start of the list, and becomes the left-most axes.
        kwargs
            All extra keywords arguments are passed to the created axes.
            If *axes_class* is given, the new axes will be created as an
            instance of the given class. Otherwise, the same class of the
            main axes will be used.
        

## AxesDivider.append_axes {doc}

        Create an axes at the given *position* with the same height
        (or width) of the main axes.

         *position*
           ["left"|"right"|"bottom"|"top"]

         *size* and *pad* should be axes_grid.axes_size compatible.
        

## HBoxDivider._determine_karray#assign:B/arg:n+1 {post}
AxK = B

## HBoxDivider._determine_karray#for:i, (r, a) in enumerate(equivalent_sizes) {lead}
populated A

## HBoxDivider._calc_offsets#for:(r, a), k in zip(appended_sizes, karray) {lead}
for s in l:

## HBoxDivider.new_locator {doc}

        Create a new `~mpl_toolkits.axes_grid.axes_divider.AxesLocator` for
        the specified cell.

        Parameters
        ----------
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        

## HBoxDivider._locate {doc}

        Parameters
        ----------
        x
        y
        w
        h
        y_equivalent_sizes
        x_appended_sizes
        figW
        figH
        

## HBoxDivider.locate {doc}

        Parameters
        ----------
        axes_divider : AxesDivider
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        axes
        renderer
        

## VBoxDivider {doc}

    The Divider class whose rectangle area is specified as a subplot geometry.
    

## VBoxDivider.new_locator {doc}

        Create a new `~mpl_toolkits.axes_grid.axes_divider.AxesLocator` for
        the specified cell.

        Parameters
        ----------
        ny, ny1 : int
            Integers specifying the row-position of the
            cell. When *ny1* is None, a single *ny*-th row is
            specified. Otherwise location of rows spanning between *ny*
            to *ny1* (but excluding *ny1*-th row) is specified.
        

## VBoxDivider.locate {doc}

        Parameters
        ----------
        axes_divider : AxesDivider
        nx, nx1 : int
            Integers specifying the column-position of the
            cell. When *nx1* is None, a single *nx*-th column is
            specified. Otherwise location of columns spanning between *nx*
            to *nx1* (but excluding *nx1*-th column) is specified.
        ny, ny1 : int
            Same as *nx* and *nx1*, but for row positions.
        axes
        renderer
        
