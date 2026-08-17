# flake8: noqa
import sys

if sys.version_info < (3, 3):
    from ._posix_wait import wait
else:
    from multiprocessing.connection import wait
