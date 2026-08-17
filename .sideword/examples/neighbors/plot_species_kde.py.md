---
style: numpy
---

## <module> {doc}

================================================
Kernel Density Estimate of Species Distributions
================================================
This shows an example of a neighbors-based query (in particular a kernel
density estimate) on geospatial data, using a Ball Tree built upon the
Haversine distance metric -- i.e. distances over points in latitude/longitude.
The dataset is provided by Phillips et. al. (2006).
If available, the example uses
`basemap <https://matplotlib.org/basemap/>`_
to plot the coast lines and national boundaries of South America.

This example does not perform any learning over the data
(see :ref:`sphx_glr_auto_examples_applications_plot_species_distribution_modeling.py` for
an example of classification based on the attributes in this dataset).  It
simply shows the kernel density estimate of observed data points in
geospatial coordinates.

The two species are:

 - `"Bradypus variegatus"
   <https://www.iucnredlist.org/species/3038/47437046>`_ ,
   the Brown-throated Sloth.

 - `"Microryzomys minutus"
   <http://www.iucnredlist.org/details/13408/0>`_ ,
   also known as the Forest Small Rice Rat, a rodent that lives in Peru,
   Colombia, Ecuador, Peru, and Venezuela.

References
----------

 * `"Maximum entropy modeling of species geographic distributions"
   <http://rob.schapire.net/papers/ecolmod.pdf>`_
   S. J. Phillips, R. P. Anderson, R. E. Schapire - Ecological Modelling,
   190:231-259, 2006.


## <module>#import:numpy {lead}
Author: Jake Vanderplas <jakevdp@cs.washington.edu>

License: BSD 3 clause

## <module>#try {lead}
if basemap is available, we'll use it.
otherwise, we'll improvise later...

## construct_grids {doc}
Construct the map grid from the batch object

    Parameters
    ----------
    batch : Batch object
        The object returned by :func:`fetch_species_distributions`

    Returns
    -------
    (xgrid, ygrid) : 1-D arrays
        The grid corresponding to the values in batch.coverages
    

## construct_grids#assign:xmin {lead}
x,y coordinates for corner cells

## construct_grids#assign:xgrid {lead}
x coordinates of the grid cells

## construct_grids#assign:ygrid {lead}
y coordinates of the grid cells

## data {lead}
Get matrices/arrays of species IDs and locations

## <module>#assign:Xtrain~2 {trail}
Convert lat/long to radians

## <module>#assign:xgrid, ygrid {lead}
Set up the data grid for the contour plot

## fig {lead}
Plot map of South America with distributions of each species

## <module>#for:i in range(2)/call:print {lead}
construct a kernel density estimate of the distribution

## Z {lead}
evaluate only on the land: -9999 indicates ocean

## levels {lead}
plot contours of the density
