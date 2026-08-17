---
style: numpy
---

## <module> {doc}

======================================================
Plot a confidence ellipse of a two-dimensional dataset
======================================================

This example shows how to plot a confidence ellipse of a
two-dimensional dataset, using its pearson correlation coefficient.

The approach that is used to obtain the correct geometry is
explained and proved here:

https://carstenschelp.github.io/2018/09/14/Plot_Confidence_Ellipse_001.html

The method avoids the use of an iterative eigen decomposition algorithm
and makes use of the fact that a normalized covariance matrix (composed of
pearson correlation coefficients and ones) is particularly easy to handle.


## confidence_ellipse {lead}
\############################################################################

The plotting function itself
""""""""""""""""""""""""""""

This function plots the confidence ellipse of the covariance of the given
array-like variables x and y. The ellipse is plotted into the given
axes-object ax.

The radiuses of the ellipse can be controlled by n_std which is the number
of standard deviations. The default value is 3 which makes the ellipse
enclose 98.9% of the points if the data is normally distributed
like in these examples (3 standard deviations in 1-D contain 99.7%
of the data, which is 98.9% of the data in 2-D).

## confidence_ellipse {doc}

    Create a plot of the covariance confidence ellipse of *x* and *y*.

    Parameters
    ----------
    x, y : array-like, shape (n, )
        Input data.

    ax : matplotlib.axes.Axes
        The axes object to draw the ellipse into.

    n_std : float
        The number of standard deviations to determine the ellipse's radiuses.

    **kwargs
        Forwarded to `~matplotlib.patches.Ellipse`

    Returns
    -------
    matplotlib.patches.Ellipse
    

## confidence_ellipse#assign:ell_radius_x {lead}
Using a special case to obtain the eigenvalues of this
two-dimensional dataset.

## confidence_ellipse#assign:scale_x {lead}
Calculating the standard deviation of x from
the squareroot of the variance and multiplying
with the given number of standard deviations.

## confidence_ellipse#assign:scale_y {lead}
calculating the standard deviation of y ...

## get_correlated_dataset {lead}
\############################################################################

A helper function to create a correlated dataset
""""""""""""""""""""""""""""""""""""""""""""""""

Creates a random two-dimensional dataset with the specified
two-dimensional mean (mu) and dimensions (scale).
The correlation can be controlled by the param 'dependency',
a 2x2 matrix.

## get_correlated_dataset#return {lead}
return x and y of the new, correlated dataset

## <module>#call:np.random.seed {lead}
\############################################################################

Positive, negative and weak correlation
"""""""""""""""""""""""""""""""""""""""

Note that the shape for the weak correlation (right) is an ellipse,
not a circle because x and y are differently scaled.
However, the fact that x and y are uncorrelated is shown by
the axes of the ellipse being aligned with the x- and y-axis
of the coordinate system.

## <module>#assign:fig, ax_nstd {lead}
\############################################################################

Different number of standard deviations
"""""""""""""""""""""""""""""""""""""""

A plot with n_std = 3 (blue), 2 (purple) and 1 (red)

## <module>#assign:fig, ax_kwargs {lead}
\############################################################################

Using the keyword arguments
"""""""""""""""""""""""""""

Use the keyword arguments specified for `matplotlib.patches.Patch` in order
to have the ellipse rendered in different ways.

## <module>#call:confidence_ellipse~4 {lead}
Plot the ellipse with zorder=0 in order to demonstrate
its transparency (caused by the use of alpha).

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.transforms.Affine2D`
   - `matplotlib.patches.Ellipse`
