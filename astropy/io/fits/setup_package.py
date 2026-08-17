
import os
import sys
from collections import defaultdict

from setuptools import Extension
from glob import glob

import numpy

from extension_helpers import pkg_config, get_compiler


def _get_compression_extension():

    debug = '--debug' in sys.argv

    cfg = defaultdict(list)
    cfg['include_dirs'].append(numpy.get_include())
    cfg['sources'].append(os.path.join(os.path.dirname(__file__),
                                       'src', 'compressionmodule.c'))

    if (int(os.environ.get('ASTROPY_USE_SYSTEM_CFITSIO', 0)) or
            int(os.environ.get('ASTROPY_USE_SYSTEM_ALL', 0))):
        for k, v in pkg_config(['cfitsio'], ['cfitsio']).items():
            cfg[k].extend(v)
    else:
        if get_compiler() == 'msvc':
            cfg['extra_compile_args'].extend(
                ['/D', 'WIN32',
                 '/D', '_WINDOWS',
                 '/D', '_MBCS',
                 '/D', '_USRDLL',
                 '/D', '_CRT_SECURE_NO_DEPRECATE',
                 '/D', 'FF_NO_UNISTD_H'])
        else:
            cfg['extra_compile_args'].extend([
                '-Wno-declaration-after-statement'
            ])

            cfg['define_macros'].append(('HAVE_UNISTD_H', None))

            if not debug:
                cfg['extra_compile_args'].extend([
                    '-Wno-strict-prototypes',
                    '-Wno-unused',
                    '-Wno-uninitialized',
                    '-Wno-unused-result',
                    '-Wno-misleading-indentation',
                    '-Wno-format-overflow',
                ])

        cfitsio_lib_path = os.path.join('cextern', 'cfitsio', 'lib')
        cfitsio_zlib_path = os.path.join('cextern', 'cfitsio', 'zlib')
        cfitsio_files = glob(os.path.join(cfitsio_lib_path, '*.c'))
        cfitsio_zlib_files = glob(os.path.join(cfitsio_zlib_path, '*.c'))
        cfg['include_dirs'].append(cfitsio_lib_path)
        cfg['include_dirs'].append(cfitsio_zlib_path)
        cfg['sources'].extend(cfitsio_files)
        cfg['sources'].extend(cfitsio_zlib_files)

    return Extension('astropy.io.fits.compression', **cfg)


def get_extensions():
    return [_get_compression_extension()]
