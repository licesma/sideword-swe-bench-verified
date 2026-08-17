---
style: numpy
---

## FILE_CACHE {lead}
Global cache for storing open files.

## FileManager {doc}
Manager for acquiring and closing a file object.

    Use FileManager subclasses (CachingFileManager in particular) on backend
    storage classes to automatically handle issues related to keeping track of
    many open files and transferring them between multiple processes.
    

## FileManager.acquire {doc}
Acquire the file object from this manager.

## FileManager.acquire_context {doc}
Context manager for acquiring a file. Yields a file object.

        The context manager unwinds any actions taken as part of acquisition
        (i.e., removes it from any cache) if an exception is raised from the
        context. It *does not* automatically close the file.
        

## FileManager.close {doc}
Close the file object associated with this manager, if needed.

## CachingFileManager {doc}
Wrapper for automatically opening and closing file objects.

    Unlike files, CachingFileManager objects can be safely pickled and passed
    between processes. They should be explicitly closed to release resources,
    but a per-process least-recently-used cache for open files ensures that you
    can safely create arbitrarily large numbers of FileManager objects.

    Don't directly close files acquired from a FileManager. Instead, call
    FileManager.close(), which ensures that closed files are removed from the
    cache as well.

    Example usage:

        manager = FileManager(open, 'example.txt', mode='w')
        f = manager.acquire()
        f.write(...)
        manager.close()  # ensures file is closed

    Note that as long as previous files are still cached, acquiring a file
    multiple times from the same FileManager is essentially free:

        f1 = manager.acquire()
        f2 = manager.acquire()
        assert f1 is f2

    

## CachingFileManager.__init__ {doc}
Initialize a CachingFileManager.

        The cache, manager_id and ref_counts arguments exist solely to
        facilitate dependency injection, and should only be set for tests.

        Parameters
        ----------
        opener : callable
            Function that when called like ``opener(*args, **kwargs)`` returns
            an open file object. The file object must implement a ``close()``
            method.
        *args
            Positional arguments for opener. A ``mode`` argument should be
            provided as a keyword argument (see below). All arguments must be
            hashable.
        mode : optional
            If provided, passed as a keyword argument to ``opener`` along with
            ``**kwargs``. ``mode='w' `` has special treatment: after the first
            call it is replaced by ``mode='a'`` in all subsequent function to
            avoid overriding the newly created file.
        kwargs : dict, optional
            Keyword arguments for opener, excluding ``mode``. All values must
            be hashable.
        lock : duck-compatible threading.Lock, optional
            Lock to use when modifying the cache inside acquire() and close().
            By default, uses a new threading.Lock() object. If set, this object
            should be pickleable.
        cache : MutableMapping, optional
            Mapping to use as a cache for open files. By default, uses xarray's
            global LRU file cache. Because ``cache`` typically points to a
            global variable and contains non-picklable file objects, an
            unpickled FileManager objects will be restored with the default
            cache.
        manager_id : hashable, optional
            Identifier for this CachingFileManager.
        ref_counts : dict, optional
            Optional dict to use for keeping track the number of references to
            the same file.
        

## CachingFileManager.__init__#if:cache is None {lead}
cache[self._key] stores the file associated with this object.

## CachingFileManager.__init__#if:manager_id is None/assign:manager_id {lead}
Each call to CachingFileManager should separately open files.

## CachingFileManager.__init__#if:ref_counts is None {lead}
ref_counts[self._key] stores the number of CachingFileManager objects
in memory referencing this same file. We use this to know if we can
close a file when the manager is deallocated.

## CachingFileManager._make_key {doc}
Make a key for caching files in the LRU cache.

## CachingFileManager._optional_lock {doc}
Context manager for optionally acquiring a lock.

## CachingFileManager.acquire {doc}
Acquire a file object from the manager.

        A new file is only opened if it has expired from the
        least-recently-used cache.

        This method uses a lock, which ensures that it is thread-safe. You can
        safely acquire a file in multiple threads at the same time, as long as
        the underlying file object is thread-safe.

        Returns
        -------
        file-like
            An open file object, as returned by ``opener(*args, **kwargs)``.
        

## CachingFileManager.acquire_context {doc}
Context manager for acquiring a file.

## CachingFileManager._acquire_with_cache_info {doc}
Acquire a file, returning the file and whether it was cached.

## CachingFileManager._acquire_with_cache_info#with:self._optional_lock(needs_lock)/try/except:KeyError/if:self._mode == "w"/assign:self._mode {lead}
ensure file doesn't get overridden when opened again

## CachingFileManager.close {doc}
Explicitly close any associated file object (if necessary).

## CachingFileManager.close#with:self._optional_lock(needs_lock) {lead}
TODO: remove needs_lock if/when we have a reentrant lock in
dask.distributed: https://github.com/dask/dask/issues/3832

## CachingFileManager.__del__#assign:ref_count {lead}
If we're the only CachingFileManger referencing a unclosed file,
remove it from the cache upon garbage collection.

We keep track of our own reference count because we don't want to
close files if another identical file manager needs it. This can
happen if a CachingFileManager is pickled and unpickled without
closing the original file.

## CachingFileManager.__del__#if:not ref_count and self._key in self._cache/if:acquire(self._lock, blocking=False)/try {lead}
Only close files if we can do so immediately.

## CachingFileManager.__getstate__ {doc}
State for pickling.

## CachingFileManager.__getstate__#assign:lock {lead}
cache is intentionally omitted: we don't want to try to serialize
these global objects.

## CachingFileManager.__setstate__ {doc}
Restore from a pickle.

## _RefCounter {doc}
Class for keeping track of reference counts.

## _HashedSequence {doc}
Speedup repeated look-ups by caching hash values.

    Based on what Python uses internally in functools.lru_cache.

    Python doesn't perform this optimization automatically:
    https://bugs.python.org/issue1462796
    

## DummyFileManager {doc}
FileManager that simply wraps an open file in the FileManager interface.

## DummyFileManager.acquire#del:needs_lock {trail}
ignored

## DummyFileManager.close#del:needs_lock {trail}
ignored
