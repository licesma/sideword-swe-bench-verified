---
style: numpy
---

## <module>#import:os.path {lead}
Copyright (c) 2011 David Warde-Farley <wardefar at iro dot umontreal dot ca>
License: BSD 3 clause

## FACES {lead}
The original data can be found at:
http://cs.nyu.edu/~roweis/data/olivettifaces.mat

## MODULE_DOCS {lead}
Grab the module-level docstring to use as a description of the
dataset

## fetch_olivetti_faces {doc}
Loader for the Olivetti faces data-set from AT&T.

    Read more in the :ref:`User Guide <olivetti_faces>`.

    Parameters
    ----------
    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    shuffle : boolean, optional
        If True the order of the dataset is shuffled to avoid having
        images of the same person grouped.

    random_state : int, RandomState instance or None, optional (default=0)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    download_if_missing : optional, True by default
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    Returns
    -------
    An object with the following attributes:

    data : numpy array of shape (400, 4096)
        Each row corresponds to a ravelled face image of original size
        64 x 64 pixels.

    images : numpy array of shape (400, 64, 64)
        Each row is a face image corresponding to one of the 40 subjects
        of the dataset.

    target : numpy array of shape (400, )
        Labels associated to each face image. Those labels are ranging from
        0-39 and correspond to the Subject IDs.

    DESCR : string
        Description of the modified Olivetti Faces Dataset.

    Notes
    ------

    This dataset consists of 10 pictures each of 40 individuals. The original
    database was available from (now defunct)

        http://www.cl.cam.ac.uk/research/dtg/attarchive/facedatabase.html

    The version retrieved here comes in MATLAB format from the personal
    web page of Sam Roweis:

        http://www.cs.nyu.edu/~roweis/

    

## fetch_olivetti_faces#if:not exists(filepath)/call:remove {lead}
delete raw .mat data

## fetch_olivetti_faces#assign:faces~1 {lead}
We want floating point data, but float32 is enough (there is only
one byte of precision in the original uint8s anyway)

## fetch_olivetti_faces#assign:target {lead}
10 images per class, 400 images total, each class is contiguous.
