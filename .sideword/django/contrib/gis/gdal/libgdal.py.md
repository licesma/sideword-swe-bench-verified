---
style: plain
---

## <module>#try {lead}
Custom library path set?

## <module>#if:lib_path/elif:os.name == 'nt'/assign:lib_names {lead}
Windows NT shared libraries

## <module>#if:lib_path/elif:os.name == 'posix'/assign:lib_names {lead}
*NIX library names.

## <module>#if:lib_names {lead}
Using the ctypes `find_library` utility  to find the
path to the GDAL library from the list of library names.

## lgdal {lead}
This loads the GDAL/OGR C library

## <module>#if:os.name == 'nt' {lead}
On Windows, the GDAL binaries have some OSR routines exported with
STDCALL, while others are not.  Thus, the library will also need to
be loaded up as WinDLL for said OSR functions that require the
different calling convention.

## std_call {doc}

    Returns the correct STDCALL function for certain OSR routines on Win32
    platforms.
    

## _version_info {lead~1}
\#### Version-information functions. ####

## _version_info {lead~2}
Returns GDAL library version information with the given key.

## gdal_version {doc}
Returns only the GDAL version number information.

## gdal_full_version {doc}
Returns the full GDAL version information.

## CPLErrorHandler {lead}
Set library error handling so as errors are logged
