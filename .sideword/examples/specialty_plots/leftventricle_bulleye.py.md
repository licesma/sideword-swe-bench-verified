---
style: numpy
---

## <module> {doc}

=======================
Left ventricle bullseye
=======================

This example demonstrates how to create the 17 segment model for the left
ventricle recommended by the American Heart Association (AHA).


## bullseye_plot {doc}

    Bullseye representation for the left ventricle.

    Parameters
    ----------
    ax : axes
    data : list of int and float
        The intensity values for each of the 17 segments
    seg_bold : list of int, optional
        A list with the segments to highlight
    cmap : ColorMap or None, optional
        Optional argument to set the desired colormap
    norm : Normalize or None, optional
        Optional argument to normalize data into the [0.0, 1.0] range


    Notes
    -----
    This function create the 17 segment model for the left ventricle according
    to the American Heart Association (AHA) [1]_

    References
    ----------
    .. [1] M. D. Cerqueira, N. J. Weissman, V. Dilsizian, A. K. Jacobs,
        S. Kaul, W. K. Laskey, D. J. Pennell, J. A. Rumberger, T. Ryan,
        and M. S. Verani, "Standardized myocardial segmentation and
        nomenclature for tomographic imaging of the heart",
        Circulation, vol. 105, no. 4, pp. 539-542, 2002.
    

## bullseye_plot#for:i in range(r.shape[0]) {lead}
Create the bound for the segment 17

## bullseye_plot#for:i in range(6)~1 {lead}
Create the bounds for the segments 1-12

## bullseye_plot#for:i in range(4)~1 {lead}
Create the bounds for the segments 13-16

## bullseye_plot#assign:r0~1 {lead}
Fill the segments 1-6

## bullseye_plot#for:i in range(6)~2/assign:theta0~1 {lead}
First segment start at 60 degrees

## bullseye_plot#assign:r0~3 {lead}
Fill the segments 7-12

## bullseye_plot#for:i in range(6)~3/assign:theta0~1 {lead}
First segment start at 60 degrees

## bullseye_plot#assign:r0~5 {lead}
Fill the segments 13-16

## bullseye_plot#for:i in range(4)~2/assign:theta0~1 {lead}
First segment start at 45 degrees

## bullseye_plot#if:data.size == 17 {lead}
Fill the segments 17

## data {lead}
Create the fake data

## <module>#assign:fig, ax {lead}
Make a figure and axes with dimensions as desired.

## axl {lead}
Create the axis for the colorbars

## cmap {lead}
Set the colormap and norm to correspond to the data for which
the colorbar will be used.

## cb1 {lead}
ColorbarBase derives from ScalarMappable and puts a colorbar
in a specified axes, so it has everything needed for a
standalone colorbar.  There are many more kwargs, but the
following gives a basic continuous colorbar with ticks
and labels.

## cmap2 {lead}
Set the colormap and norm to correspond to the data for which
the colorbar will be used.

## cb2 {lead}
ColorbarBase derives from ScalarMappable and puts a colorbar
in a specified axes, so it has everything needed for a
standalone colorbar.  There are many more kwargs, but the
following gives a basic continuous colorbar with ticks
and labels.

## cmap3 {lead}
The second example illustrates the use of a ListedColormap, a
BoundaryNorm, and extended ends to show the "over" and "under"
value colors.

## bounds {lead}
If a ListedColormap is used, the length of the bounds array must be
one greater than the length of the color list.  The bounds must be
monotonically increasing.

## cb3#arg:boundaries {lead}
to use 'extend', you must
specify two extra boundaries:

## cb3#arg:ticks {trail}
optional

## <module>#call:bullseye_plot~1 {lead}
Create the 17 segment model
