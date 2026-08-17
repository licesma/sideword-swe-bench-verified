---
style: plain
---

## <module> {doc}
Plotting module for Sympy.

A plot is represented by the ``Plot`` class that contains a reference to the
backend and a list of the data series to be plotted. The data series are
instances of classes meant to simplify getting points and meshes from sympy
expressions. ``plot_backends`` is a dictionary with all the backends.

This module gives only the essential. For all the fancy stuff use directly
the backend. You can get the backend wrapper for every plot from the
``_backend`` attribute. Moreover the data series classes have various useful
methods like ``get_points``, ``get_segments``, ``get_meshes``, etc, that may
be useful if you wish to use another plotting library.

Especially if you need publication ready graphs and this module is not enough
for you - just get the ``_backend`` attribute and add whatever you want
directly to it. In the case of matplotlib (the common way to graph data in
python) just copy ``_backend.fig`` which is the figure and ``_backend.ax``
which is the axis and work on them as you would on any other matplotlib object.

Simplicity of code takes much greater importance than performance. Don't use it
if you care at all about performance. A new backend instance is initialized
every time you call ``show()`` and the old one is left to the garbage collector.


## <module>#import:sympy.plotting.textplot {lead~1}
N.B.
When changing the minimum module version for matplotlib, please change
the same in the `SymPyDocTestFinder`` in `sympy/utilities/runtests.py`

## <module>#import:sympy.plotting.textplot {lead~2}
Backend specific imports - textplot

## _show {lead}
Global variable
Set to False when running tests / doctests so that the plots don't show.

## unset_show {doc}

    Disable show(). For use in the tests.
    

## Plot {lead}
\#############################################################################
The public interface
\#############################################################################

## Plot {doc}
The central class of the plotting module.

    For interactive work the function ``plot`` is better suited.

    This class permits the plotting of sympy expressions using numerous
    backends (matplotlib, textplot, the old pyglet module for sympy, Google
    charts api, etc).

    The figure can contain an arbitrary number of plots of sympy expressions,
    lists of coordinates of points, etc. Plot has a private attribute _series that
    contains all data series to be plotted (expressions for lines or surfaces,
    lists of points, etc (all subclasses of BaseSeries)). Those data series are
    instances of classes not imported by ``from sympy import *``.

    The customization of the figure is on two levels. Global options that
    concern the figure as a whole (eg title, xlabel, scale, etc) and
    per-data series options (eg name) and aesthetics (eg. color, point shape,
    line type, etc.).

    The difference between options and aesthetics is that an aesthetic can be
    a function of the coordinates (or parameters in a parametric plot). The
    supported values for an aesthetic are:
    - None (the backend uses default values)
    - a constant
    - a function of one variable (the first coordinate or parameter)
    - a function of two variables (the first and second coordinate or
    parameters)
    - a function of three variables (only in nonparametric 3D plots)
    Their implementation depends on the backend so they may not work in some
    backends.

    If the plot is parametric and the arity of the aesthetic function permits
    it the aesthetic is calculated over parameters and not over coordinates.
    If the arity does not permit calculation over parameters the calculation is
    done over coordinates.

    Only cartesian coordinates are supported for the moment, but you can use
    the parametric plots to plot in polar, spherical and cylindrical
    coordinates.

    The arguments for the constructor Plot must be subclasses of BaseSeries.

    Any global option can be specified as a keyword argument.

    The global options for a figure are:

    - title : str
    - xlabel : str
    - ylabel : str
    - legend : bool
    - xscale : {'linear', 'log'}
    - yscale : {'linear', 'log'}
    - axis : bool
    - axis_center : tuple of two floats or {'center', 'auto'}
    - xlim : tuple of two floats
    - ylim : tuple of two floats
    - aspect_ratio : tuple of two floats or {'auto'}
    - autoscale : bool
    - margin : float in [0, 1]

    The per data series options and aesthetics are:
    There are none in the base series. See below for options for subclasses.

    Some data series support additional aesthetics or options:

    ListSeries, LineOver1DRangeSeries, Parametric2DLineSeries,
    Parametric3DLineSeries support the following:

    Aesthetics:

    - line_color : function which returns a float.

    options:

    - label : str
    - steps : bool
    - integers_only : bool

    SurfaceOver2DRangeSeries, ParametricSurfaceSeries support the following:

    aesthetics:

    - surface_color : function which returns a float.
    

## Plot.title {lead}
 Options for the graph as a whole.
 The possible values for each option are described in the docstring of
Plot. They are based purely on convention, no checking is done.

## Plot._series {lead}
Contains the data objects to be plotted. The backend should be smart
enough to iterate over this list.

## Plot.backend {lead}
The backend type. On every show() a new backend instance is created
in self._backend which is tightly coupled to the Plot instance
(thanks to the parent attribute of the backend).

## Plot.__init__#for:key, val in kwargs.items() {lead}
The keyword arguments should only contain options for the plot.

## Plot.show#if:hasattr(self, '_backend') {lead}
TODO move this to the backend (also for save)

## PlotGrid.__init__ {doc}

        Parameters
        ==========

        nrows : The number of rows that should be in the grid of the
                required subplot
        ncolumns : The number of columns that should be in the grid
                   of the required subplot

        nrows and ncolumns together define the required grid

        Arguments
        =========

        A list of predefined plot objects entered in a row-wise sequence
        i.e. plot objects which are to be in the top row of the required
        grid are written first, then the second row objects and so on

        Keyword arguments
        =================

        show : Boolean
               The default value is set to ``True``. Set show to ``False`` and
               the function will not display the subplot. The returned instance
               of the ``PlotGrid`` class can then be used to save or display the
               plot by calling the ``save()`` and ``show()`` methods
               respectively.
        

## BaseSeries {lead~1}
\#############################################################################
Data Series
\#############################################################################
TODO more general way to calculate aesthetics (see get_color_array)

## BaseSeries {lead~2}
\## The base class for all series

## BaseSeries {doc}
Base class for the data objects containing stuff to be plotted.

    The backend should check if it supports the data series that it's given.
    (eg TextBackend supports only LineOver1DRange).
    It's the backend responsibility to know how to use the class of
    data series that it's given.

    Some data series classes are grouped (using a class attribute like is_2Dline)
    according to the api they present (based only on convention). The backend is
    not obliged to use that api (eg. The LineOver1DRange belongs to the
    is_2Dline group and presents the get_points method, but the
    TextBackend does not use the get_points method).
    

## BaseSeries.is_2Dline {lead}
Some flags follow. The rationale for using flags instead of checking base
classes is that setting multiple flags is simpler than multiple
inheritance.

## BaseSeries.is_2Dline {post}
Some of the backends expect:
 - get_points returning 1D np.arrays list_x, list_y
 - get_segments returning np.array (done in Line2DBaseSeries)
 - get_color_array returning 1D np.array (done in Line2DBaseSeries)
with the colors calculated at the points from get_points

## BaseSeries.is_3Dline {post}
Some of the backends expect:
 - get_points returning 1D np.arrays list_x, list_y, list_y
 - get_segments returning np.array (done in Line2DBaseSeries)
 - get_color_array returning 1D np.array (done in Line2DBaseSeries)
with the colors calculated at the points from get_points

## BaseSeries.is_3Dsurface {post}
Some of the backends expect:
  - get_meshes returning mesh_x, mesh_y, mesh_z (2D np.arrays)
  - get_points an alias for get_meshes

## BaseSeries.is_contour {post}
Some of the backends expect:
  - get_meshes returning mesh_x, mesh_y, mesh_z (2D np.arrays)
  - get_points an alias for get_meshes

## BaseSeries.is_implicit {post}
Some of the backends expect:
  - get_meshes returning mesh_x (1D array), mesh_y(1D array,
    mesh_z (2D np.arrays)
  - get_points an alias for get_meshes
Different from is_contour as the colormap in backend will be
different

## BaseSeries.is_parametric {post}
The calculation of aesthetics expects:
  - get_parameter_points returning one or two np.arrays (1D or 2D)
used for calculation aesthetics

## Line2DBaseSeries {lead}
\## 2D lines

## Line2DBaseSeries {doc}
A base class for 2D lines.

    - adding the label, steps and only_integers options
    - making is_2Dline true
    - defining get_segments and get_color_array
    

## Line2DBaseSeries.get_color_array#if:hasattr(c, '__call__')/if:nargs == 1 and self.is_parametric/else/if:nargs == 1/else {trail}
only if the line is 3D (otherwise raises an error)

## List2DSeries {doc}
Representation for a line consisting of list of points.

## LineOver1DRangeSeries {doc}
Representation for a line consisting of a SymPy expression over a range.

## LineOver1DRangeSeries.get_segments {doc}

        Adaptively gets segments for plotting.

        The adaptive sampling is done by recursively checking if three
        points are almost collinear. If they are not collinear, then more
        points are added between those points.

        References
        ==========
        [1] Adaptive polygonal approximation of parametric curves,
            Luiz Henrique de Figueiredo.

        

## LineOver1DRangeSeries.get_segments.sample {doc}
 Samples recursively if three points are almost collinear.
                For depth < 6, points are added irrespective of whether they
                satisfy the collinearity condition or not. The maximum depth
                allowed is 12.
                

## LineOver1DRangeSeries.get_segments.sample#assign:random {lead}
Randomly sample to avoid aliasing.

## LineOver1DRangeSeries.get_segments.sample#if:depth > self.depth {lead}
Maximum depth

## LineOver1DRangeSeries.get_segments.sample#if:depth > self.depth/elif:depth < 6 {lead}
Sample irrespective of whether the line is flat till the
depth of 6. We are not using linspace to avoid aliasing.

## LineOver1DRangeSeries.get_segments.sample#if:depth > self.depth/elif:p[1] is None and q[1] is None {lead}
Sample ten points if complex values are encountered
at both ends. If there is a real value in between, then
sample those points further.

## LineOver1DRangeSeries.get_segments.sample#if:depth > self.depth/elif:p[1] is None or q[1] is None or new_point[1] is None or not flat(p, new_point, q) {lead}
Sample further if one of the end points in None( i.e. a complex
value) or the three points are not almost collinear.

## Parametric2DLineSeries {doc}
Representation for a line consisting of two parametric sympy expressions
    over a range.

## Parametric2DLineSeries.get_segments {doc}

        Adaptively gets segments for plotting.

        The adaptive sampling is done by recursively checking if three
        points are almost collinear. If they are not collinear, then more
        points are added between those points.

        References
        ==========
        [1] Adaptive polygonal approximation of parametric curves,
            Luiz Henrique de Figueiredo.

        

## Parametric2DLineSeries.get_segments.sample {doc}
 Samples recursively if three points are almost collinear.
            For depth < 6, points are added irrespective of whether they
            satisfy the collinearity condition or not. The maximum depth
            allowed is 12.
            

## Parametric2DLineSeries.get_segments.sample#assign:np {lead}
Randomly sample to avoid aliasing.

## Parametric2DLineSeries.get_segments.sample#if:depth > self.depth {lead}
Maximum depth

## Parametric2DLineSeries.get_segments.sample#if:depth > self.depth/elif:depth < 6 {lead}
Sample irrespective of whether the line is flat till the
depth of 6. We are not using linspace to avoid aliasing.

## Parametric2DLineSeries.get_segments.sample#if:depth > self.depth/elif:(p[0] is None and q[1] is None) or (p[1] is None and q[1] is None) {lead}
Sample ten points if complex values are encountered
at both ends. If there is a real value in between, then
sample those points further.

## Parametric2DLineSeries.get_segments.sample#if:depth > self.depth/elif:p[0] is None or p[1] is None or q[1] is None or q[0] is None or not flat(p, new_point, q) {lead}
Sample further if one of the end points in None( ie a complex
value) or the three points are not almost collinear.

## Line3DBaseSeries {lead}
\## 3D lines

## Line3DBaseSeries {doc}
A base class for 3D lines.

    Most of the stuff is derived from Line2DBaseSeries.

## Parametric3DLineSeries {doc}
Representation for a 3D line consisting of two parametric sympy
    expressions and a range.

## SurfaceBaseSeries {lead}
\## Surfaces

## SurfaceBaseSeries {doc}
A base class for 3D surfaces.

## SurfaceOver2DRangeSeries {doc}
Representation for a 3D surface consisting of a sympy expression and 2D
    range.

## ParametricSurfaceSeries {doc}
Representation for a 3D surface consisting of three parametric sympy
    expressions and a range.

## ContourSeries {lead}
\## Contours

## ContourSeries {doc}
Representation for a contour plot.

## ContourSeries.is_contour {lead}
The code is mostly repetition of SurfaceOver2DRange.
Presently used in contour_plot function

## BaseBackend {lead}
\#############################################################################
Backends
\#############################################################################

## MatplotlibBackend {lead}
\# don't have to check for the success of importing matplotlib in each case;
\# we will only be using this backend if we can successfully import matploblib

## MatplotlibBackend.__init__#for:i, series in enumerate(series_list)/if:any(are_3D) and not all(are_3D)/elif:all(are_3D)/assign:mpl_toolkits {lead}
mpl_toolkits.mplot3d is necessary for
projection='3d'

## MatplotlibBackend._process_series#for:s in series/if:s.is_2Dline {lead}
Create the collections

## MatplotlibBackend._process_series#for:s in series/if:s.is_2Dline/elif:s.is_3Dline/assign:mpl_toolkits {lead}
TODO too complicated, I blame matplotlib

## MatplotlibBackend._process_series#for:s in series/if:s.is_2Dline/elif:s.is_implicit/call:ax.spines['left'].set_smart_bounds {lead}
Smart bounds have to be set to False for implicit plots.

## MatplotlibBackend._process_series#for:s in series/if:s.is_2Dline/elif:s.is_implicit/if:len(points) == 2/assign:x, y {lead}
interval math plotting

## MatplotlibBackend._process_series#for:s in series/if:s.is_2Dline/elif:s.is_implicit/if:len(points) == 2/else/assign:ListedColormap {lead}
use contourf or contour depending on whether it is
an inequality or equality.
XXX: ``contour`` plots multiple lines. Should be fixed.

## MatplotlibBackend._process_series#for:s in series/if:hasattr(s, 'label') {lead}
Customise the collections with the corresponding per-series
options.

## MatplotlibBackend._process_series#for:s in series/if:s.is_3Dsurface and s.surface_color/if:self.matplotlib.__version__ < "1.2.0" {trail}
TODO in the distant future remove this check

## MatplotlibBackend._process_series#assign:mpl_toolkits {lead}
Set global options.
TODO The 3D stuff
XXX The order of those is important.

## MatplotlibBackend._process_series#if:not isinstance(ax, Axes3D) or self.matplotlib.__version__ >= '1.2.0' {trail}
XXX in the distant future remove this check

## MatplotlibBackend.process_series {doc}

        Iterates over every ``Plot`` object and further calls
        _process_series()
        

## MatplotlibBackend.show#if:_show {lead}
TODO after fixing https://github.com/ipython/ipython/issues/1255
you can uncomment the next line and remove the pyplot.show() call
self.fig.show()

## centers_of_segments {lead}
\#############################################################################
Finding the centers of line segments or mesh faces
\#############################################################################

## flat {doc}
Checks whether three points are almost collinear

## flat#assign:vector_a {lead}
Workaround plotting piecewise (#8577):
  workaround for `lambdify` in `.experimental_lambdify` fails
  to return numerical values in some cases. Lower-level fix
  in `lambdify` is possible.

## _matplotlib_list {doc}

    Returns lists for matplotlib ``fill`` command from a list of bounding
    rectangular intervals
    

## _matplotlib_list#if:len(interval_list)/else/call:xlist.extend {lead}
XXX Ugly hack. Matplotlib does not accept empty lists for ``fill``

## plot {lead~1}
\###New API for plotting module ####

## plot {lead~2}
TODO: Add color arrays for plots.
TODO: Add more plotting options for 3d plots.
TODO: Adaptive sampling for 3D plots.

## plot_contour {doc}

    Draws contour plot of a function

    Usage
    =====

    Single plot

    ``plot_contour(expr, range_x, range_y, **kwargs)``

    If the ranges are not specified, then a default range of (-10, 10) is used.

    Multiple plot with the same range.

    ``plot_contour(expr1, expr2, range_x, range_y, **kwargs)``

    If the ranges are not specified, then a default range of (-10, 10) is used.

    Multiple plots with different ranges.

    ``plot_contour((expr1, range_x, range_y), (expr2, range_x, range_y), ..., **kwargs)``

    Ranges have to be specified for every expression.

    Default range may change in the future if a more advanced default range
    detection algorithm is implemented.

    Arguments
    =========

    ``expr`` : Expression representing the function along x.

    ``range_x``: (x, 0, 5), A 3-tuple denoting the range of the x
    variable.

    ``range_y``: (y, 0, 5), A 3-tuple denoting the range of the y
     variable.

    Keyword Arguments
    =================

    Arguments for ``ContourSeries`` class:

    ``nb_of_points_x``: int. The x range is sampled uniformly at
    ``nb_of_points_x`` of points.

    ``nb_of_points_y``: int. The y range is sampled uniformly at
    ``nb_of_points_y`` of points.

    Aesthetics:

    ``surface_color``: Function which returns a float. Specifies the color for
    the surface of the plot. See ``sympy.plotting.Plot`` for more details.

    If there are multiple plots, then the same series arguments are applied to
    all the plots. If you want to set these options separately, you can index
    the returned ``Plot`` object and set it.

    Arguments for ``Plot`` class:

    ``title`` : str. Title of the plot.

    See Also
    ========
    Plot, ContourSeries
    

## check_arguments#if:expr_len > 1 and isinstance(args[0], Expr)/if:len(args) < expr_len {lead}
Multiple expressions same range.
The arguments are tuples when the expression length is
greater than 1.

## check_arguments#if:expr_len > 1 and isinstance(args[0], Expr)/if:len(args) == expr_len + nb_of_free_symbols/assign:plots {lead}
Ranges given

## check_arguments#if:isinstance(args[0], Expr) or (isinstance(args[0], Tuple) and len(args[0]) == expr_len and expr_len != 3)/for:i in range(len(args)) {lead}
Cannot handle expressions with number of expression = 3. It is
not possible to differentiate between expressions and ranges.
Series of plots with same range

## check_arguments#if:isinstance(args[0], Expr) or (isinstance(args[0], Tuple) and len(args[0]) == expr_len and expr_len != 3)/if:len(args) == i + nb_of_free_symbols and isinstance(args[i], Tuple)/else/assign:default_range {lead}
Use default ranges.

## check_arguments#if:isinstance(args[0], Expr) or (isinstance(args[0], Tuple) and len(args[0]) == expr_len and expr_len != 3)/elif:isinstance(args[0], Tuple) and len(args[0]) == expr_len + nb_of_free_symbols/for:arg in args {lead}
Multiple plots with different ranges.
