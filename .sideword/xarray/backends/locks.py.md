---
style: numpy
---

## SerializableLock {lead}
no need to worry about serializing the lock

## HDF5_LOCK {lead}
Locks used by multiple backends.
Neither HDF5 nor the netCDF-C library are thread-safe.

## _get_multiprocessing_lock#del:key {lead}
TODO: make use of the key -- maybe use locket.py?
https://github.com/mwilliamson/locket.py

## _get_multiprocessing_lock#del:key {trail}
unused

## _get_lock_maker {doc}
Returns an appropriate function for creating resource locks.

    Parameters
    ----------
    scheduler : str or None
        Dask scheduler being used.

    See Also
    --------
    dask.utils.get_scheduler_lock
    

## _get_lock_maker#if:scheduler is None/elif:scheduler == "distributed"/try {lead}
Lazy import distributed since it is can add a significant
amount of time to import

## _get_scheduler {doc}
Determine the dask scheduler that is being used.

    None is returned if no dask scheduler is active.

    See Also
    --------
    dask.base.get_scheduler
    

## _get_scheduler#try~1/import:dask {lead}
Fix for bug caused by dask installation that doesn't involve the toolz library
Issue: 4164

## _get_scheduler#try~3/if:actual_get is dask.multiprocessing.get {lead}
As of dask=2.6, dask.multiprocessing requires cloudpickle to be installed
Dependency removed in https://github.com/dask/dask/pull/5511

## get_write_lock {doc}
Get a scheduler appropriate lock for writing to the given resource.

    Parameters
    ----------
    key : str
        Name of the resource for which to acquire a lock. Typically a filename.

    Returns
    -------
    Lock object that can be used like a threading.Lock object.
    

## acquire {doc}
Acquire a lock, possibly in a non-blocking fashion.

    Includes backwards compatibility hacks for old versions of Python, dask
    and dask-distributed.
    

## acquire#if:blocking/return {lead}
no arguments needed

## acquire#if:blocking/else/return {lead}
"blocking" keyword argument not supported for:
- threading.Lock on Python 2.
- dask.SerializableLock with dask v1.0.0 or earlier.
- multiprocessing.Lock calls the argument "block" instead.
- dask.distributed.Lock uses the blocking argument as the first one

## CombinedLock {doc}
A combination of multiple locks.

    Like a locked door, a CombinedLock is locked if any of its constituent
    locks are locked.
    

## CombinedLock.locks#arg:set(locks)/arg:locks {trail}
remove duplicates

## DummyLock {doc}
DummyLock provides the lock API without any actual locking.

## combine_locks {doc}
Combine a sequence of locks into a single lock.

## ensure_lock {doc}
Ensure that the given object is a lock.
