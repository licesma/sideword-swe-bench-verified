---
style: plain
---

## GEOIP_SETTINGS {lead}
Creating the settings dictionary with any settings, if needed.

## <module>#if:lib_path {lead}
The shared library for the GeoIP C API.  May be downloaded
 from http://www.maxmind.com/download/geoip/api/c/

## <module>#if:lib_path/else/assign:lib_name {lead}
TODO: Is this really the library name for Windows?

## <module>#if:lib_name {lead}
Getting the path to the GeoIP library.

## <module>#if:os.name == 'nt' {lead}
Getting the C `free` for the platform.
