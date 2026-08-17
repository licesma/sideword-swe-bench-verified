---
style: numpy
---

## <module> {doc}

=============================
Species distribution modeling
=============================

Modeling species' geographic distributions is an important
problem in conservation biology. In this example, we
model the geographic distribution of two South American
mammals given past observations and 14 environmental
variables. Since we have only positive examples (there are
no unsuccessful observations), we cast this problem as a
density estimation problem and use the :class:`~sklearn.svm.OneClassSVM`
as our modeling tool. The dataset is provided by Phillips et. al. (2006).
If available, the example uses
`basemap <https://matplotlib.org/basemap/>`_
to plot the coast lines and national boundaries of South America.

The two species are:

 - `"Bradypus variegatus"
   <http://www.iucnredlist.org/details/3038/0>`_ ,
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



## <module>#import:time {lead}
Authors: Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Jake Vanderplas <vanderplas@astro.washington.edu>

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

## create_species_bunch {doc}
Create a bunch with information about a particular organism

    This will use the test/train record arrays to extract the
    data specific to the given species name.
    

## create_species_bunch#for:label, pts in points.items()/assign:pts {lead}
choose points associated with the desired species

## create_species_bunch#for:label, pts in points.items()/assign:ix {lead}
determine coverage values for each of the training & testing points

## plot_species_distribution {doc}

    Plot the species distribution.
    

## plot_species_distribution#assign:data {lead}
Load the compressed data

## plot_species_distribution#assign:xgrid, ygrid {lead}
Set up the data grid

## plot_species_distribution#assign:X, Y {lead}
The grid in x,y coordinates

## plot_species_distribution#assign:BV_bunch {lead}
create a bunch for each species

## plot_species_distribution#call:np.random.seed {lead}
background points (grid coordinates) for evaluation

## plot_species_distribution#assign:land_reference {lead}
We'll make use of the fact that coverages[6] has measurements at all
land points.  This will help us decide between land and water.

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch]) {lead}
Fit, predict, and plot for each species.

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/assign:mean {lead}
Standardize features

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/call:print~3 {lead}
Fit OneClassSVM

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/call:plt.subplot {lead}
Plot map of South America

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/assign:Z~1 {lead}
Predict species distribution using the training data

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/assign:idx {lead}
We'll predict only for the land points.

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/call:plt.contourf {lead}
plot contours of the prediction

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/call:plt.scatter~1 {lead}
scatter training/testing points

## plot_species_distribution#for:i, species in enumerate([BV_bunch, MM_bunch])/assign:pred_background {lead}
Compute AUC with regards to background points
