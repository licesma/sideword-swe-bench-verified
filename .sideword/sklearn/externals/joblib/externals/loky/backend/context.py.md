---
style: plain
---

## <module>#import:__future__ {lead}
\##############################################################################
Basic context management with LokyContext and  provides
compat for UNIX 2.7 and 3.3

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/context.py
 * Create a context ensuring loky uses only objects that are compatible
 * Add LokyContext to the list of context of multiprocessing so loky can be
   used with multiprocessing.set_start_method
 * Add some compat function for python2.7 and 3.3.


## get_context~1#assign:method {lead}
Try to overload the default context

## get_context~1#if:method == "fork"/call:warnings.warn {lead}
If 'fork' is explicitly requested, warn user about potential
issues.

## _tls {lead}
Mechanism to check that the current thread is spawning a process

## cpu_count {doc}
Return the number of CPUs the current process can use.

    The returned number of CPUs accounts for:
     * the number of CPUs in the system, as given by
       ``multiprocessing.cpu_count``;
     * the CPU affinity settings of the current process
       (available with Python 3.4+ on some Unix systems);
     * CFS scheduler CPU bandwidth limit (available on Linux only, typically
       set by docker and similar container orchestration systems);
     * the value of the LOKY_MAX_CPU_COUNT environment variable if defined.
    and is given as the minimum of these constraints.
    It is also always larger or equal to 1.
    

## cpu_count#assign:cpu_count_affinity {lead}
Number of available CPUs given affinity settings

## cpu_count#assign:cpu_count_cfs {lead}
CFS scheduler CPU bandwidth limit
available in Linux since 2.6 kernel

## cpu_count#if:os.path.exists(cfs_quota_fname) and os.path.exists(cfs_period_fname)/if:cfs_quota_us > 0 and cfs_period_us > 0/assign:cpu_count_cfs {lead}
Make sure this quantity is an int as math.ceil returns a
float in python2.7. (See issue #165)

## cpu_count#assign:cpu_count_loky {lead}
User defined soft-limit passed as an loky specific environment variable.

## LokyContext {doc}
Context relying on the LokyProcess.

## LokyContext.Queue {doc}
Returns a queue object

## LokyContext.SimpleQueue {doc}
Returns a queue object

## LokyContext.Pipe {doc}
Returns two connection object connected by a pipe

## LokyContext.Manager {doc}
Returns a manager object

## LokyContext.Semaphore {doc}
Returns a semaphore object

## LokyContext.BoundedSemaphore {doc}
Returns a bounded semaphore object

## LokyContext.Lock {doc}
Returns a lock object

## LokyContext.RLock {doc}
Returns a recurrent lock object

## LokyContext.Condition {doc}
Returns a condition object

## LokyContext.Event {doc}
Returns an event object

## LokyInitMainContext {doc}
Extra context with LokyProcess, which does load the main module

    This context is used for compatibility in the case ``cloudpickle`` is not
    present on the running system. This permits to load functions defined in
    the ``main`` module, using proper safeguards. The declaration of the
    ``executor`` should be protected by ``if __name__ == "__main__":`` and the
    functions and variable used from main should be out of this block.

    This mimics the default behavior of multiprocessing under Windows and the
    behavior of the ``spawn`` start method on a posix system for python3.4+.
    For more details, see the end of the following section of python doc
    https://docs.python.org/3/library/multiprocessing.html#multiprocessing-programming
    
