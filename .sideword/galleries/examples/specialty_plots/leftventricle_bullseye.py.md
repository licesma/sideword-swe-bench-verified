---
style: numpy
---

## <module> {doc}

=======================
Left ventricle bullseye
=======================

This example demonstrates how to create the 17 segment model for the left
ventricle recommended by the American Heart Association (AHA).

.. redirect-from:: /gallery/specialty_plots/leftventricle_bulleye

See also the :doc:`/gallery/pie_and_polar_charts/nested_pie` example.


## bullseye_plot {doc}

    Bullseye representation for the left ventricle.

    Parameters
    ----------
    ax : axes
    data : list[float]
        The intensity values for each of the 17 segments.
    seg_bold : list[int], optional
        A list with the segments to highlight.
    cmap : colormap, default: "viridis"
        Colormap for the data.
    norm : Normalize or None, optional
        Normalizer for the data.

    Notes
    -----
    This function creates the 17 segment model for the left ventricle according
    to the American Heart Association (AHA) [1]_

    References
    ----------
    .. [1] M. D. Cerqueira, N. J. Weissman, V. Dilsizian, A. K. Jacobs,
        S. Kaul, W. K. Laskey, D. J. Pennell, J. A. Rumberger, T. Ryan,
        and M. S. Verani, "Standardized myocardial segmentation and
        nomenclature for tomographic imaging of the heart",
        Circulation, vol. 105, no. 4, pp. 539-542, 2002.
    

## bullseye_plot#call:ax.grid/arg:False {trail}
Remove grid

## bullseye_plot#for:start, stop, r_in, r_out in [ (0, 6, r[2], r[3]), (6, 12, r[1], r[2]), (12, 16, r[0], r[1]), (16, 17, 0, r[0]), ] {lead}
Fill segments 1-6, 7-12, 13-16.

## bullseye_plot#for:start, stop, r_in, r_out in [ (0, 6, r[2], r[3]), (6, 12, r[1], r[2]), (12, 16, r[0], r[1]), ] {lead}
Now, draw the segment borders.  In order for the outer bold borders not
to be covered by inner segments, the borders are all drawn separately
after the segments have all been filled.  We also disable clipping, which
would otherwise affect the outermost segment edges.
Draw edges of segments 1-6, 7-12, 13-16.

## bullseye_plot#call:ax.plot {lead}
Draw edge of segment 17 -- here; the edge needs to be drawn differently,
using plot().

## data {lead}
Create the fake data

## fig {lead}
Make a figure and axes with dimensions as desired.

## cmap {lead}
Set the colormap and norm to correspond to the data for which
the colorbar will be used.

## <module>#call:fig.colorbar~1 {lead}
Create an empty ScalarMappable to set the colorbar's colormap and norm.
The following gives a basic continuous colorbar with ticks and labels.

## cmap2 {lead}
And again for the second colorbar.

## cmap3 {lead}
The second example illustrates the use of a ListedColormap, a
BoundaryNorm, and extended ends to show the "over" and "under"
value colors.

## bounds {lead}
If a ListedColormap is used, the length of the bounds array must be
one greater than the length of the color list.  The bounds must be
monotonically increasing.

## <module>#call:fig.colorbar~3/arg:ticks {trail}
optional

## <module>#call:bullseye_plot~1 {lead}
Create the 17 segment model
