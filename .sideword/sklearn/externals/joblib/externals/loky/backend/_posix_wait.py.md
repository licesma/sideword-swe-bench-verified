---
style: plain
---

## <module> {lead}
\##############################################################################
Compat for wait function on UNIX based system

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/connection.py (17/02/2017)
 * Backport wait function to python2.7


## <module>#if:SYSTEM == 'Darwin' and ctypes is not None/elif:SYSTEM == 'Linux' and ctypes is not None/import:ctypes {lead}
from stackoverflow:
questions/1205722/how-do-i-get-monotonic-time-durations-in-python

## CLOCK_MONOTONIC {trail}
see <linux/time.h>

## _poll~1#if:timeout is not None/assign:timeout/arg:timeout * 1000 {trail}
timeout is in milliseconds

## wait {doc}

    Wait till an object in object_list is ready/readable.
    Returns list of those objects which are ready/readable.
    
