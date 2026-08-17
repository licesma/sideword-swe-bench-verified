---
style: numpy
---

## <module> {doc}

Helpers for logging.

This module needs much love to become useful.


## <module>#import:__future__ {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2008 Gael Varoquaux
License: BSD Style, 3 clauses.

## _squeeze_time {doc}
Remove .1s to the time under Windows: this is the time it take to
    stat files. This is needed to make results similar to timings under
    Unix, for tests
    

## Logger {lead}
\##############################################################################
class `Logger`
\##############################################################################

## Logger {doc}
 Base class for logging messages.
    

## Logger.__init__ {doc}

            Parameters
            ----------
            depth: int, optional
                The depth of objects printed.
        

## Logger.debug#call:logging.debug {lead}
XXX: This conflicts with the debug flag used in children class

## Logger.format {doc}
 Return the formatted representation of the object.
        

## PrintTime {lead}
\##############################################################################
class `PrintTime`
\##############################################################################

## PrintTime {doc}
 Print and log messages while keeping track of time.
    

## PrintTime.last_time {lead}
XXX: Need argument docstring

## PrintTime.__init__#if:logfile is not None/if:os.path.exists(logfile)/for:i in range(1, 9) {lead}
Rotate the logs

## PrintTime.__init__#if:logfile is not None/if:os.path.exists(logfile)/try {lead}
Use a copy rather than a move, so that a process
monitoring this file does not get lost.

## PrintTime.__init__#if:logfile is not None/try/except:*/expr:""" Multiprocessing writing to files can create race conditions. Rather fail silently than crash the computation. """ {post}
XXX: We actually need a debug flag to disable this
silent failure.

## PrintTime.__call__ {doc}
 Print the time elapsed between the last call and the current
            call, with an optional message.
        

## PrintTime.__call__#if:not total/else/assign:time_lapse {lead}
FIXME: Too much logic duplicated

## PrintTime.__call__#if:self.logfile is not None/try/except:*/expr:""" Multiprocessing writing to files can create race conditions. Rather fail silently than crash the calculation. """ {post}
XXX: We actually need a debug flag to disable this
silent failure.
