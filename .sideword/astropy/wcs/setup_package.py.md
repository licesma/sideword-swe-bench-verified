---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## determine_64_bit_int {doc}

    The only configuration parameter needed at compile-time is how to
    specify a 64-bit signed integer.  Python's ctypes module can get us
    that information.
    If we can't be absolutely certain, we default to "long long int",
    which is correct on most platforms (x86, x86_64).  If we find
    platforms where this heuristic doesn't work, we may need to
    hardcode for them.
    

## write_wcsconfig_h {doc}

    Writes out the wcsconfig.h header with local configuration.
    

## generate_c_docstrings {lead}
\#####################################################################
GENERATE DOCSTRINGS IN C

## get_wcslib_cfg#if:( int(os.environ.get("ASTROPY_USE_SYSTEM_WCSLIB", 0)) or int(os.environ.get("ASTROPY_USE_SYSTEM_ALL", 0)) ) and not sys.platform == "win32"/else/assign:wcslib_path/arg:"cextern" {trail}
Path to wcslib

## get_wcslib_cfg#if:( int(os.environ.get("ASTROPY_USE_SYSTEM_WCSLIB", 0)) or int(os.environ.get("ASTROPY_USE_SYSTEM_ALL", 0)) ) and not sys.platform == "win32"/else/assign:wcslib_cpath/arg:wcslib_path {trail}
Path to wcslib source files

## get_wcslib_cfg#if:debug/else/call:cfg["define_macros"].append {lead}
Define ECHO as nothing to prevent spurious newlines from
printing within the libwcs parser

## get_wcslib_cfg#if:sys.platform == "win32"/call:cfg["define_macros"].extend {lead}
These are written into wcsconfig.h, but that file is not
used by all parts of wcslib.

## get_wcslib_cfg#if:sys.platform == "win32"/call:cfg["define_macros"].extend/arg:[ ("YY_NO_UNISTD_H", None), ("_CRT_SECURE_NO_WARNINGS", None), ("_NO_OLDNAMES", None), ("NO_OLDNAMES", None), ("__STDC__", None), ]/item:("_NO_OLDNAMES", None)/item:"_NO_OLDNAMES" {trail}
for mingw32

## get_wcslib_cfg#if:sys.platform == "win32"/call:cfg["define_macros"].extend/arg:[ ("YY_NO_UNISTD_H", None), ("_CRT_SECURE_NO_WARNINGS", None), ("_NO_OLDNAMES", None), ("NO_OLDNAMES", None), ("__STDC__", None), ]/item:("NO_OLDNAMES", None)/item:"NO_OLDNAMES" {trail}
for mingw64

## get_wcslib_cfg#if:sys.platform == "win32"/call:cfg["define_macros"].extend/arg:[ ("YY_NO_UNISTD_H", None), ("_CRT_SECURE_NO_WARNINGS", None), ("_NO_OLDNAMES", None), ("NO_OLDNAMES", None), ("__STDC__", None), ]/item:("__STDC__", None)/item:"__STDC__" {trail}
for MSVC

## get_wcslib_cfg#if:get_compiler() == "unix" {lead}
For 4.7+ enable C99 syntax in older compilers (need 'gnu99' std for gcc)

## get_wcslib_cfg#if:get_compiler() in ("unix", "mingw32") {lead}
Squelch a few compilation warnings in WCSLIB

## get_extensions#assign:cfg~1 {lead}
\#####################################################################
DISTUTILS SETUP

## get_extensions#assign:wcslib_files {lead}
List of wcslib files to compile

## get_extensions#assign:astropy_wcs_files {lead}
List of astropy.wcs files to compile

## get_extensions#assign:wcslib_headers {lead}
Copy over header files from WCSLIB into the installed version of Astropy
so that other Python packages can write extensions that link to it. We
do the copying here then include the data in [options.package_data] in
the setup.cfg file
