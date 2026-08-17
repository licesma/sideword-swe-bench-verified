import os
import sys
import warnings


mp = int(os.environ.get('JOBLIB_MULTIPROCESSING', 1)) or None
if mp:
    try:
        import multiprocessing as mp
    except ImportError:
        mp = None

if mp is not None:
    try:
        if sys.version_info < (3, 3):
            Semaphore = mp.Semaphore
        else:
            ctx = mp.get_context('spawn')
            Semaphore = ctx.Semaphore
        _sem = Semaphore()
        del _sem
    except (ImportError, OSError) as e:
        mp = None
        warnings.warn('%s.  joblib will operate in serial mode' % (e,))


if mp is not None:
    try:
        from multiprocessing.context import assert_spawning
    except ImportError:
        from multiprocessing.forking import assert_spawning
else:
    assert_spawning = None
