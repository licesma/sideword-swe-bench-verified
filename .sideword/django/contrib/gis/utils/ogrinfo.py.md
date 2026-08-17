---
style: plain
---

## <module> {doc}

This module includes some utility functions for inspecting the layout
of a GDAL data source -- the functionality is analogous to the output
produced by the `ogrinfo` utility.


## ogrinfo {doc}

    Walks the available layers in the supplied `data_source`, displaying
    the fields for the first `num_features` features.
    

## ogrinfo#if:isinstance(data_source, str) {lead}
Checking the parameters.
