---
style: numpy
---

## <module> {lead}
Copyright (c) 2010 Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## <module> {doc}
Glue code to load http://mlcomp.org data as a scikit.learn dataset

## LOADERS {lead}
TODO: implement the remaining domain formats

## load_mlcomp {doc}
Load a datasets as downloaded from http://mlcomp.org

    Parameters
    ----------

    name_or_id : int or str
        The integer id or the string name metadata of the MLComp
        dataset to load

    set_ : str, default='raw'
        Select the portion to load: 'train', 'test' or 'raw'

    mlcomp_root : str, optional
        The filesystem path to the root folder where MLComp datasets
        are stored, if mlcomp_root is None, the MLCOMP_DATASETS_HOME
        environment variable is looked up instead.

    **kwargs : domain specific kwargs to be passed to the dataset loader.

    Read more in the :ref:`User Guide <datasets>`.

    Returns
    -------

    data : Bunch
        Dictionary-like object, the interesting attributes are:
        'filenames', the files holding the raw to learn, 'target', the
        classification labels (integer index), 'target_names',
        the meaning of the labels, and 'DESCR', the full description of the
        dataset.

    Note on the lookup process: depending on the type of name_or_id,
    will choose between integer id lookup or metadata name lookup by
    looking at the unzipped archives and metadata file.

    TODO: implement zip dataset loading too
    

## load_mlcomp#if:isinstance(name_or_id, numbers.Integral) {lead}
dataset lookup

## load_mlcomp#if:isinstance(name_or_id, numbers.Integral)/assign:dataset_path {lead}
id lookup

## load_mlcomp#if:isinstance(name_or_id, numbers.Integral)/else/assign:dataset_path {lead}
assume name based lookup

## load_mlcomp#assign:metadata {lead}
loading the dataset metadata
