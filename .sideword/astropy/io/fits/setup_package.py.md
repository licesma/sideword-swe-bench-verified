---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## _get_compression_extension#if:int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))/else/if:get_compiler() == 'msvc'/call:cfg['extra_compile_args'].extend {lead}
These come from the CFITSIO vcc makefile, except the last
which ensures on windows we do not include unistd.h (in regular
compilation of cfitsio, an empty file would be generated)

## _get_compression_extension#if:int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))/else/if:get_compiler() == 'msvc'/else/if:not debug/call:cfg['extra_compile_args'].extend {lead}
these switches are to silence warnings from compiling CFITSIO
For full silencing, some are added that only are used in
later versions of gcc (versions approximate; see #6474)

## _get_compression_extension#if:int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))/else/if:get_compiler() == 'msvc'/else/if:not debug/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-unused-result' {trail}
gcc >~4.8

## _get_compression_extension#if:int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))/else/if:get_compiler() == 'msvc'/else/if:not debug/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-misleading-indentation' {trail}
gcc >~7.2

## _get_compression_extension#if:int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))/else/if:get_compiler() == 'msvc'/else/if:not debug/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-format-overflow' {trail}
gcc >~7.2
