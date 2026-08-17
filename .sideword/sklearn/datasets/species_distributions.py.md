---
style: numpy
---

## <module> {doc}

=============================
Species distribution dataset
=============================

This dataset represents the geographic distribution of species.
The dataset is provided by Phillips et. al. (2006).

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

`"Maximum entropy modeling of species geographic distributions"
<http://rob.schapire.net/papers/ecolmod.pdf>`_ S. J. Phillips,
R. P. Anderson, R. E. Schapire - Ecological Modelling, 190:231-259, 2006.

Notes
-----

For an example of using this dataset, see
:ref:`examples/applications/plot_species_distribution_modeling.py
<sphx_glr_auto_examples_applications_plot_species_distribution_modeling.py>`.


## <module>#import:io {lead}
Authors: Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Jake Vanderplas <vanderplas@astro.washington.edu>

License: BSD 3 clause

## SAMPLES {lead}
The original data can be found at:
http://biodiversityinformatics.amnh.org/open_source/maxent/samples.zip

## COVERAGES {lead}
The original data can be found at:
http://biodiversityinformatics.amnh.org/open_source/maxent/coverages.zip

## _load_coverage {doc}
Load a coverage file from an open file object.

    This will return a numpy array of the given dtype
    

## _load_csv {doc}
Load csv file.

    Parameters
    ----------
    F : file object
        CSV file open in byte mode.

    Returns
    -------
    rec : np.ndarray
        record array representing the data
    

## _load_csv#if:PY3_OR_LATER/assign:names {lead}
Numpy recarray wants Python 3 str but not bytes...

## _load_csv#if:PY3_OR_LATER/else/assign:names {lead}
Numpy recarray wants Python 2 str but not unicode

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

## fetch_species_distributions {doc}
Loader for species distribution dataset from Phillips et. al. (2006)

    Read more in the :ref:`User Guide <datasets>`.

    Parameters
    ----------
    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    download_if_missing : optional, True by default
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    Returns
    --------
    The data is returned as a Bunch object with the following attributes:

    coverages : array, shape = [14, 1592, 1212]
        These represent the 14 features measured at each point of the map grid.
        The latitude/longitude values for the grid are discussed below.
        Missing data is represented by the value -9999.

    train : record array, shape = (1623,)
        The training points for the data.  Each point has three fields:

        - train['species'] is the species name
        - train['dd long'] is the longitude, in degrees
        - train['dd lat'] is the latitude, in degrees

    test : record array, shape = (619,)
        The test points for the data.  Same format as the training data.

    Nx, Ny : integers
        The number of longitudes (x) and latitudes (y) in the grid

    x_left_lower_corner, y_left_lower_corner : floats
        The (x,y) position of the lower-left corner, in degrees

    grid_size : float
        The spacing between points of the grid, in degrees

    References
    ----------

    * `"Maximum entropy modeling of species geographic distributions"
      <http://rob.schapire.net/papers/ecolmod.pdf>`_
      S. J. Phillips, R. P. Anderson, R. E. Schapire - Ecological Modelling,
      190:231-259, 2006.

    Notes
    -----

    This dataset represents the geographic distribution of species.
    The dataset is provided by Phillips et. al. (2006).

    The two species are:

    - `"Bradypus variegatus"
      <http://www.iucnredlist.org/details/3038/0>`_ ,
      the Brown-throated Sloth.

    - `"Microryzomys minutus"
      <http://www.iucnredlist.org/details/13408/0>`_ ,
      also known as the Forest Small Rice Rat, a rodent that lives in Peru,
      Colombia, Ecuador, Peru, and Venezuela.

    - For an example of using this dataset with scikit-learn, see
      :ref:`examples/applications/plot_species_distribution_modeling.py
      <sphx_glr_auto_examples_applications_plot_species_distribution_modeling.py>`.
    

## fetch_species_distributions#assign:extra_params {lead}
Define parameters for the data files.  These should not be changed
unless the data model changes.  They will be saved in the npz file
with the downloaded data.

## fetch_species_distributions#if:not exists(archive_path)/with:np.load(samples_path) {trail}
samples.zip is a valid npz

## fetch_species_distributions#if:not exists(archive_path)/with:np.load(coverages_path) {trail}
coverages.zip is a valid npz
