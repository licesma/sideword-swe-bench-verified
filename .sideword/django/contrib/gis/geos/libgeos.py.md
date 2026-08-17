---
style: plain
---

## <module> {doc}

 This module houses the ctypes initialization procedures, as well
 as the notice and error handler function callbacks (get called
 when an error occurs in GEOS).

 This module also houses GEOS Pointer utilities, including
 get_pointer_arr(), and GEOM_PTR.


## load_geos#try {lead}
Custom library path set?

## load_geos#if:lib_path {lead}
Setting the appropriate names for the GEOS-C library.

## load_geos#if:lib_path/elif:os.name == 'nt'/assign:lib_names {lead}
Windows NT libraries

## load_geos#if:lib_path/elif:os.name == 'posix'/assign:lib_names {lead}
*NIX libraries

## load_geos#if:lib_names {lead}
Using the ctypes `find_library` utility to find the path to the GEOS
shared library.  This is better than manually specifying each library name
and extension (e.g., libgeos_c.[so|so.1|dylib].).

## load_geos#if:lib_path is None {lead}
No GEOS library could be found.

## load_geos#assign:_lgeos {lead}
Getting the GEOS C library.  The C interface (CDLL) is used for
both *NIX and Windows.
See the GEOS C API source code for more details on the library function calls:
 http://geos.refractions.net/ro/doxygen_docs/html/geos__c_8h-source.html

## load_geos#assign:_lgeos.initGEOS_r.restype {lead}
Here we set up the prototypes for the initGEOS_r and finishGEOS_r
routines.  These functions aren't actually called until they are
attached to a GEOS context handle -- this actually occurs in
geos/prototypes/threadsafe.py.

## NOTICEFUNC {lead}
The notice and error handler C function callback definitions.
Supposed to mimic the GEOS message handler (C below):
 typedef void (*GEOSMessageHandler)(const char *fmt, ...);

## GEOSGeom_t {lead~1}
\#### GEOS Geometry C data structures, and utility functions. ####

## GEOSGeom_t {lead~2}
Opaque GEOS geometry structures, used for GEOM_PTR and CS_PTR

## GEOM_PTR {lead}
Pointers to opaque GEOS geometry structures.

## get_pointer_arr {lead}
Used specifically by the GEOSGeom_createPolygon and GEOSGeom_createCollection
 GEOS routines

## get_pointer_arr {doc}
Gets a ctypes pointer array (of length `n`) for GEOSGeom_t opaque pointer.

## GEOSFuncFactory {doc}

    Lazy loading of GEOS functions.
    

## geos_version {lead}
Returns the string version of the GEOS library. Have to set the restype
explicitly to c_char_p to ensure compatibility across 32 and 64-bit platforms.

## version_regex {lead}
Regular expression should be able to parse version strings such as
'3.0.0rc4-CAPI-1.3.3', '3.0.0-CAPI-1.4.1', '3.4.0dev-CAPI-1.8.0' or '3.4.0dev-CAPI-1.8.0 r0'

## geos_version_info {doc}

    Returns a dictionary containing the various version metadata parsed from
    the GEOS version string, including the version number, whether the version
    is a release candidate (and what number release candidate), and the C API
    version.
    
