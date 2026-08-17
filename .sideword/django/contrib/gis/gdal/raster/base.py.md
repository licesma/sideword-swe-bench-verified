---
style: plain
---

## GDALRasterBase {doc}

    Attributes that exist on both GDALRaster and GDALBand.
    

## GDALRasterBase.metadata~1 {doc}

        Return the metadata for this raster or band. The return value is a
        nested dictionary, where the first-level key is the metadata domain and
        the second-level is the metadata item names and values for that domain.
        

## GDALRasterBase.metadata~1#assign:domain_list {lead}
The initial metadata domain list contains the default domain.
The default is returned if domain name is None.

## GDALRasterBase.metadata~1#assign:meta_list {lead}
Get additional metadata domains from the raster.

## GDALRasterBase.metadata~1#if:meta_list/assign:counter {lead}
The number of domains is unknown, so retrieve data until there
are no more values in the ctypes array.

## GDALRasterBase.metadata~1#call:capi.free_dsl {lead}
Free domain list array.

## GDALRasterBase.metadata~1#assign:result {lead}
Retrieve metadata values for each domain.

## GDALRasterBase.metadata~1#for:domain in domain_list/assign:data {lead}
Get metadata for this domain.

## GDALRasterBase.metadata~1#for:domain in domain_list/assign:domain_meta {lead}
The number of metadata items is unknown, so retrieve data until
there are no more values in the ctypes array.

## GDALRasterBase.metadata~1#for:domain in domain_list/assign:result[domain or 'DEFAULT'] {lead}
The default domain values are returned if domain is None.

## GDALRasterBase.metadata~2 {doc}

        Set the metadata. Update only the domains that are contained in the
        value dictionary.
        

## GDALRasterBase.metadata~2#for:domain, metadata in value.items() {lead}
Loop through domains.

## GDALRasterBase.metadata~2#for:domain, metadata in value.items()/assign:domain {lead}
Set the domain to None for the default, otherwise encode.

## GDALRasterBase.metadata~2#for:domain, metadata in value.items()/for:meta_name, meta_value in metadata.items() {lead}
Set each metadata entry separately.
