---
style: numpy
---

## <module> {doc}
Loader for the Labeled Faces in the Wild (LFW) dataset

This dataset is a collection of JPEG pictures of famous people collected
over the internet, all details are available on the official website:

    http://vis-www.cs.umass.edu/lfw/

Each picture is centered on a single face. The typical task is called
Face Verification: given a pair of two pictures, a binary classifier
must predict whether the two images are from the same person.

An alternative task, Face Recognition or Face Identification is:
given the picture of the face of an unknown person, identify the name
of the person by referring to a gallery of previously seen pictures of
identified persons.

Both Face Verification and Face Recognition are tasks that are typically
performed on the output of a model trained to perform Face Detection. The
most popular model for Face Detection is called Viola-Johns and is
implemented in the OpenCV library. The LFW faces were extracted by this face
detector from various online websites.


## <module> {lead}
Copyright (c) 2011 Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## ARCHIVE {lead}
The original data can be found in:
http://vis-www.cs.umass.edu/lfw/lfw.tgz

## FUNNELED_ARCHIVE {lead}
The original funneled data can be found in:
http://vis-www.cs.umass.edu/lfw/lfw-funneled.tgz

## TARGETS {lead}
The original target data can be found in:
http://vis-www.cs.umass.edu/lfw/pairsDevTrain.txt',
http://vis-www.cs.umass.edu/lfw/pairsDevTest.txt',
http://vis-www.cs.umass.edu/lfw/pairs.txt',

## scale_face {doc}
Scale back to 0-1 range in case of normalization for plotting

## check_fetch_lfw {lead}

Common private utilities for data fetching from the original LFW website
local disk caching, and image decoding.


## check_fetch_lfw {doc}
Helper function to download any missing LFW data

## _load_imgs {doc}
Internally used to load images

## _load_imgs#import:..externals._pilutil {lead}
import PIL only when needed

## _load_imgs#assign:default_slice {lead}
compute the portion of the images to load to respect the slice_ parameter
given by the caller

## _load_imgs#assign:n_faces {lead}
allocate some contiguous memory to host the decoded image slices

## _load_imgs#for:i, file_path in enumerate(file_paths) {lead}
iterate over the collected file path to load the jpeg files as numpy
arrays

## _load_imgs#for:i, file_path in enumerate(file_paths)/assign:img {lead}
Checks if jpeg reading worked. Refer to issue #3594 for more
details.

## _load_imgs#for:i, file_path in enumerate(file_paths)/assign:face~2 {trail}
scale uint8 coded colors to the [0.0, 1.0] floats

## _load_imgs#for:i, file_path in enumerate(file_paths)/if:not color/assign:face {lead}
average the color channels to compute a gray levels
representation

## _fetch_lfw_people {lead}

Task #1:  Face Identification on picture with names


## _fetch_lfw_people {doc}
Perform the actual data loading for the lfw people dataset

    This operation is meant to be cached by a joblib wrapper.
    

## _fetch_lfw_people#assign:person_names, file_paths {lead}
scan the data folder content to retain people with more that
`min_faces_per_person` face pictures

## _fetch_lfw_people#assign:indices {lead}
shuffle the faces with a deterministic RNG scheme to avoid having
all faces of the same person in a row, as it would break some
cross validation and learning algorithms such as SGD and online
k-means that make an IID assumption

## fetch_lfw_people {doc}
Loader for the Labeled Faces in the Wild (LFW) people dataset

    This dataset is a collection of JPEG pictures of famous people
    collected on the internet, all details are available on the
    official website:

        http://vis-www.cs.umass.edu/lfw/

    Each picture is centered on a single face. Each pixel of each channel
    (color in RGB) is encoded by a float in range 0.0 - 1.0.

    The task is called Face Recognition (or Identification): given the
    picture of a face, find the name of the person given a training set
    (gallery).

    The original images are 250 x 250 pixels, but the default slice and resize
    arguments reduce them to 62 x 47.

    Parameters
    ----------
    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    funneled : boolean, optional, default: True
        Download and use the funneled variant of the dataset.

    resize : float, optional, default 0.5
        Ratio used to resize the each face picture.

    min_faces_per_person : int, optional, default None
        The extracted dataset will only retain pictures of people that have at
        least `min_faces_per_person` different pictures.

    color : boolean, optional, default False
        Keep the 3 RGB channels instead of averaging them to a single
        gray level channel. If color is True the shape of the data has
        one more dimension than the shape with color = False.

    slice_ : optional
        Provide a custom 2D slice (height, width) to extract the
        'interesting' part of the jpeg files and avoid use statistical
        correlation from the background

    download_if_missing : optional, True by default
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    Returns
    -------
    dataset : dict-like object with the following attributes:

    dataset.data : numpy array of shape (13233, 2914)
        Each row corresponds to a ravelled face image of original size 62 x 47
        pixels. Changing the ``slice_`` or resize parameters will change the
        shape of the output.

    dataset.images : numpy array of shape (13233, 62, 47)
        Each row is a face image corresponding to one of the 5749 people in
        the dataset. Changing the ``slice_`` or resize parameters will change
        the shape of the output.

    dataset.target : numpy array of shape (13233,)
        Labels associated to each face image. Those labels range from 0-5748
        and correspond to the person IDs.

    dataset.DESCR : string
        Description of the Labeled Faces in the Wild (LFW) dataset.
    

## fetch_lfw_people#assign:m {lead}
wrap the loader in a memoizing function that will return memmaped data
arrays for optimal memory usage

## fetch_lfw_people#assign:faces, target, target_names {lead}
load and memoize the pairs as np arrays

## fetch_lfw_people#return {lead}
pack the results as a Bunch instance

## _fetch_lfw_pairs {lead}

Task #2:  Face Verification on pairs of face pictures


## _fetch_lfw_pairs {doc}
Perform the actual data loading for the LFW pairs dataset

    This operation is meant to be cached by a joblib wrapper.
    

## _fetch_lfw_pairs#with:open(index_file_path, 'rb') {lead}
parse the index file to find the number of pairs to be able to allocate
the right amount of memory before starting to decode the jpeg files

## _fetch_lfw_pairs#assign:target {lead}
iterating over the metadata lines for each pair to find the filename to
decode and load in memory

## fetch_lfw_pairs {doc}
Loader for the Labeled Faces in the Wild (LFW) pairs dataset

    This dataset is a collection of JPEG pictures of famous people
    collected on the internet, all details are available on the
    official website:

        http://vis-www.cs.umass.edu/lfw/

    Each picture is centered on a single face. Each pixel of each channel
    (color in RGB) is encoded by a float in range 0.0 - 1.0.

    The task is called Face Verification: given a pair of two pictures,
    a binary classifier must predict whether the two images are from
    the same person.

    In the official `README.txt`_ this task is described as the
    "Restricted" task.  As I am not sure as to implement the
    "Unrestricted" variant correctly, I left it as unsupported for now.

      .. _`README.txt`: http://vis-www.cs.umass.edu/lfw/README.txt

    The original images are 250 x 250 pixels, but the default slice and resize
    arguments reduce them to 62 x 47.

    Read more in the :ref:`User Guide <labeled_faces_in_the_wild>`.

    Parameters
    ----------
    subset : optional, default: 'train'
        Select the dataset to load: 'train' for the development training
        set, 'test' for the development test set, and '10_folds' for the
        official evaluation set that is meant to be used with a 10-folds
        cross validation.

    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By
        default all scikit-learn data is stored in '~/scikit_learn_data'
        subfolders.

    funneled : boolean, optional, default: True
        Download and use the funneled variant of the dataset.

    resize : float, optional, default 0.5
        Ratio used to resize the each face picture.

    color : boolean, optional, default False
        Keep the 3 RGB channels instead of averaging them to a single
        gray level channel. If color is True the shape of the data has
        one more dimension than the shape with color = False.

    slice_ : optional
        Provide a custom 2D slice (height, width) to extract the
        'interesting' part of the jpeg files and avoid use statistical
        correlation from the background

    download_if_missing : optional, True by default
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    Returns
    -------
    The data is returned as a Bunch object with the following attributes:

    data : numpy array of shape (2200, 5828). Shape depends on ``subset``.
        Each row corresponds to 2 ravel'd face images of original size 62 x 47
        pixels. Changing the ``slice_``, ``resize`` or ``subset`` parameters
        will change the shape of the output.

    pairs : numpy array of shape (2200, 2, 62, 47). Shape depends on
            ``subset``.
        Each row has 2 face images corresponding to same or different person
        from the dataset containing 5749 people. Changing the ``slice_``,
        ``resize`` or ``subset`` parameters will change the shape of the
        output.

    target : numpy array of shape (2200,). Shape depends on ``subset``.
        Labels associated to each pair of images. The two label values being
        different persons or the same person.

    DESCR : string
        Description of the Labeled Faces in the Wild (LFW) dataset.

    

## fetch_lfw_pairs#assign:m {lead}
wrap the loader in a memoizing function that will return memmaped data
arrays for optimal memory usage

## fetch_lfw_pairs#assign:label_filenames {lead}
select the right metadata file according to the requested subset

## fetch_lfw_pairs#assign:pairs, target, target_names {lead}
load and memoize the pairs as np arrays

## fetch_lfw_pairs#return {lead}
pack the results as a Bunch instance
