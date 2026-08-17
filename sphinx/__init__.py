

import os
import warnings
from os import path

from .deprecation import RemovedInNextVersionWarning

if 'PYTHONWARNINGS' not in os.environ:
    warnings.filterwarnings('default', category=RemovedInNextVersionWarning)
warnings.filterwarnings('ignore', "'U' mode is deprecated",
                        DeprecationWarning, module='docutils.io')
warnings.filterwarnings('ignore', 'The frontend.Option class .*',
                        DeprecationWarning, module='docutils.frontend')

__version__ = '7.1.0'
__display_version__ = __version__

version_info = (7, 1, 0, 'beta', 0)

package_dir = path.abspath(path.dirname(__file__))

_in_development = True
if _in_development:
    import subprocess

    try:
        ret = subprocess.run(
            ['git', 'show', '-s', '--pretty=format:%h'],
            cwd=package_dir,
            capture_output=True,
            encoding='ascii',
        ).stdout
        if ret:
            __display_version__ += '+/' + ret.strip()
        del ret
    finally:
        del subprocess
del _in_development
