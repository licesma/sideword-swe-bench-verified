---
style: plain
---

## <module> {doc}

==========================
Tricontour Smooth Delaunay
==========================

Demonstrates high-resolution tricontouring of a random set of points;
a `matplotlib.tri.TriAnalyzer` is used to improve the plot quality.

The initial data points and triangular grid for this demo are:

- a set of random points is instantiated, inside [-1, 1] x [-1, 1] square
- A Delaunay triangulation of these points is then computed, of which a
  random subset of triangles is masked out by the user (based on
  *init_mask_frac* parameter). This simulates invalidated data.

The proposed generic procedure to obtain a high resolution contouring of such
a data set is the following:

1. Compute an extended mask with a `matplotlib.tri.TriAnalyzer`, which will
   exclude badly shaped (flat) triangles from the border of the
   triangulation. Apply the mask to the triangulation (using set_mask).
2. Refine and interpolate the data using a `matplotlib.tri.UniformTriRefiner`.
3. Plot the refined data with `~.axes.Axes.tricontour`.



## experiment_res {lead}
----------------------------------------------------------------------------
Analytical test function
----------------------------------------------------------------------------

## experiment_res {doc}
An analytic function representing experiment results.

## n_test {lead~1}
----------------------------------------------------------------------------
Generating the initial data test points and triangulation for the demo
----------------------------------------------------------------------------
User parameters for data test points

## n_test {lead~2}
Number of test data points, tested from 3 to 5000 for subdiv=3

## subdiv {lead}
Number of recursive subdivisions of the initial mesh for smooth plots.
Values >3 might result in a very high number of triangles for the refine
mesh: new triangles numbering = (4**subdiv)*ntri

## init_mask_frac {lead}
Float > 0. adjusting the proportion of (invalid) initial triangles which will
be masked out. Enter 0 for no mask.

## min_circle_ratio {lead}
Minimum circle ratio - border triangles with circle ratio below this will be
masked if they touch a border. Suggested value 0.01; use -1 to keep all
triangles.

## random_gen {lead}
Random points

## tri {lead}
meshing with Delaunay triangulation

## mask_init {lead}
Some invalid data are masked out

## mask {lead}
----------------------------------------------------------------------------
Improving the triangulation before high-res plots: removing flat triangles
----------------------------------------------------------------------------
masking badly shaped triangles at the border of the triangular mesh.

## refiner {lead}
refining the data

## z_expected {lead}
analytical 'results' for comparison

## flat_tri {lead}
for the demo: loading the 'flat' triangles for plot

## plot_tri {lead}
----------------------------------------------------------------------------
Now the plots
----------------------------------------------------------------------------
User options for plots

## plot_tri {trail}
plot of base triangulation

## plot_masked_tri {trail}
plot of excessively flat excluded triangles

## plot_refi_tri {trail}
plot of refined triangulation

## plot_expected {trail}
plot of analytical function values for comparison

## levels {lead}
Graphical options for tricontouring

## <module>#call:ax.tricontour {lead}
1) plot of the refined (computed) data contours:

## <module>#if:plot_expected {lead}
2) plot of the expected (analytical) data contours (dashed):

## <module>#if:plot_refi_tri {lead}
3) plot of the fine mesh on which interpolation was done:

## <module>#if:plot_tri {lead}
4) plot of the initial 'coarse' mesh:

## <module>#if:plot_masked_tri {lead}
4) plot of the unvalidated triangles from naive Delaunay Triangulation:

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.tricontour` / `matplotlib.pyplot.tricontour`
   - `matplotlib.axes.Axes.tricontourf` / `matplotlib.pyplot.tricontourf`
   - `matplotlib.axes.Axes.triplot` / `matplotlib.pyplot.triplot`
   - `matplotlib.tri`
   - `matplotlib.tri.Triangulation`
   - `matplotlib.tri.TriAnalyzer`
   - `matplotlib.tri.UniformTriRefiner`
