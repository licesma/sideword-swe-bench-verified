---
style: numpy
---

## remove_duplicates#assign:entrypoints {lead}
sort and group entrypoints by name

## remove_duplicates#assign:unique_entrypoints {lead}
check if there are multiple entrypoints for the same name

## remove_duplicates#for:name, matches in entrypoints_grouped/assign:matches {lead}
remove equal entrypoints

## list_engines {doc}

    Return a dictionary of available engines and their BackendEntrypoint objects.

    Returns
    -------
    dictionary

    Notes
    -----
    This function lives in the backends namespace (``engs=xr.backends.list_engines()``).
    If available, more information is available about each backend via ``engs["eng_name"]``.

    # New selection mechanism introduced with Python 3.10. See GH6514.
    

## get_backend {doc}
Select open_dataset method based on current engine.
