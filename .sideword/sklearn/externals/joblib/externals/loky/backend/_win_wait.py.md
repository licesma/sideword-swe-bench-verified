---
style: plain
---

## <module> {lead}
\##############################################################################
Compat for wait function on Windows system

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/connection.py (17/02/2017)
 * Backport wait function to python2.7


## <module>#if:sys.platform == 'win32' and sys.version_info[:2] < (3, 3)/try/import:time/item:monotonic {post}
Backward old for crappy old Python that did not have cross-platform
monotonic clock by default.

## GetTickCount64 {lead}
TODO: do we want to add support for cygwin at some point? See:
https://github.com/atdt/monotonic/blob/master/monotonic.py

## monotonic {doc}
Monotonic clock, cannot go backward.

## wait {doc}
Backward compat for python2.7

        This function wait for either:
        * one connection is ready for read,
        * one process handle has exited or got killed,
        * timeout is reached. Note that this function has a precision of 2
          msec.
        

## wait#while:True/assign:ready {lead}
We cannot use select as in windows it only support sockets
