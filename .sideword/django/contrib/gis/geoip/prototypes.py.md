---
style: plain
---

## GeoIPRecord {lead}
\#### GeoIP C Structure definitions ####

## GeoIPRecord._fields_#item:('dma_code', c_int) {lead}
TODO: In 1.4.6 this changed from `int dma_code;` to
`union {int metro_code; int dma_code;};`.  Change
to a `ctypes.Union` in to accommodate in future when
pre-1.4.6 versions are no longer distributed.

## <module>#if:hasattr(lgeoip, 'GeoIP_lib_version') {lead~1}
\#### ctypes function prototypes ####

## <module>#if:hasattr(lgeoip, 'GeoIP_lib_version') {lead~2}
GeoIP_lib_version appeared in version 1.4.7.

## GeoIPRecord_delete {lead}
For freeing memory allocated within a record

## check_record {lead}
For retrieving records by name or address.

## check_record#if:result/assign:rec {lead}
Checking the pointer to the C structure, if valid pull out elements
into a dictionary.

## check_record#if:result/assign:encoding {lead}
Now converting the strings to unicode using the proper encoding.

## check_record#if:result/call:GeoIPRecord_delete {lead}
Free the memory allocated for the struct & return.

## GeoIP_open {lead}
For opening & closing GeoIP database files.

## geoip_char_p {lead}
This is so the string pointer can be freed within Python.

## string_output {lead}
String output routines.
