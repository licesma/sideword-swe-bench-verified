---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## _get_compression_extension#assign:cfg {lead}
'numpy' will be replaced with the proper path to the numpy includes

## _get_compression_extension#if:not setup_helpers.use_system_library('cfitsio')/if:setup_helpers.get_compiler_option() == 'msvc'/call:cfg['extra_compile_args'].extend {lead}
These come from the CFITSIO vcc makefile, except the last
which ensures on windows we do not include unistd.h (in regular
compilation of cfitsio, an empty file would be generated)

## _get_compression_extension#if:not setup_helpers.use_system_library('cfitsio')/if:setup_helpers.get_compiler_option() == 'msvc'/else/if:not get_distutils_build_option('debug')/call:cfg['extra_compile_args'].extend {lead}
these switches are to silence warnings from compiling CFITSIO
For full silencing, some are added that only are used in
later versions of gcc (versions approximate; see #6474)

## _get_compression_extension#if:not setup_helpers.use_system_library('cfitsio')/if:setup_helpers.get_compiler_option() == 'msvc'/else/if:not get_distutils_build_option('debug')/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-unused-result' {trail}
gcc >~4.8

## _get_compression_extension#if:not setup_helpers.use_system_library('cfitsio')/if:setup_helpers.get_compiler_option() == 'msvc'/else/if:not get_distutils_build_option('debug')/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-misleading-indentation' {trail}
gcc >~7.2

## _get_compression_extension#if:not setup_helpers.use_system_library('cfitsio')/if:setup_helpers.get_compiler_option() == 'msvc'/else/if:not get_distutils_build_option('debug')/call:cfg['extra_compile_args'].extend/arg:[ '-Wno-strict-prototypes', '-Wno-unused', '-Wno-uninitialized', '-Wno-unused-result', '-Wno-misleading-indentation', '-Wno-format-overflow', ]/item:'-Wno-format-overflow' {trail}
gcc >~7.2

## get_package_data#return {lead}
Installs the testing data files
