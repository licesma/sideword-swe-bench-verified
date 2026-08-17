---
style: numpy
---

## <module> {doc}

Useful for:

* users learning xarray
* building tutorials in the documentation.



## open_dataset {lead}
idea borrowed from Seaborn

## open_dataset {doc}

    Open a dataset from the online repository (requires internet).

    If a local copy is found then always use that to avoid network traffic.

    Parameters
    ----------
    name : str
        Name of the file containing the dataset. If no suffix is given, assumed
        to be netCDF ('.nc' is appended)
        e.g. 'air_temperature'
    cache_dir : str, optional
        The directory in which to search for and write cached data.
    cache : bool, optional
        If True, then cache data locally for use on subsequent calls
    github_url : str
        Github repository where the data is stored
    branch : str
        The git branch to download from
    kws : dict, optional
        Passed to xarray.open_dataset

    See Also
    --------
    xarray.open_dataset

    

## open_dataset#if:not _os.path.exists(localfile)/if:not _os.path.isdir(longdir) {lead}
This will always leave this directory on disk.
May want to add an option to remove it.

## load_dataset {doc}

    Open, load into memory, and close a dataset from the online repository
    (requires internet).

    See Also
    --------
    open_dataset
    
