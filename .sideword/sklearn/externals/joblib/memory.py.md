---
style: numpy
---

## <module> {doc}

A context object for caching a function's return value each time it
is called with the same input arguments.



## <module> {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## <module>#import:. {lead}
Local imports

## extract_first_line {lead~1}
TODO: The following object should have a data store object as a sub
object, and the interface to persist and query should be separated in
the data store.

This would enable creating 'Memory' objects with a different logic for
pickling that would simply span a MemorizedFunc with the same
store (or do we want to copy it to avoid cross-talks?), for instance to
implement HDF5 pickling.

## extract_first_line {lead~2}
TODO: Same remark for the logger, and probably use the Python logging
mechanism.

## extract_first_line {doc}
 Extract the first line information from the function code
        text if available.
    

## JobLibCollisionWarning {doc}
 Warn that there might be a collision between names of functions.
    

## register_store_backend {doc}
Extend available store backends.

    The Memory, MemorizeResult and MemorizeFunc objects are designed to be
    agnostic to the type of store used behind. By default, the local file
    system is used but this function gives the possibility to extend joblib's
    memory pattern with other types of storage such as cloud storage (S3, GCS,
    OpenStack, HadoopFS, etc) or blob DBs.

    Parameters
    ----------
    backend_name: str
        The name identifying the store backend being registered. For example,
        'local' is used with FileSystemStoreBackend.
    backend: StoreBackendBase subclass
        The name of a class that implements the StoreBackendBase interface.

    

## _store_backend_factory {doc}
Return the correct store object for the given location.

## _store_backend_factory#if:isinstance(location, StoreBackendBase)/elif:isinstance(location, _basestring)/for:backend_key, backend_obj in _STORE_BACKENDS.items() {lead}
The location is not a local file system, we look in the
registered backends if there's one matching the given backend
name.

## _store_backend_factory#if:isinstance(location, StoreBackendBase)/elif:isinstance(location, _basestring)/if:obj is None {lead}
By default, we assume the FileSystemStoreBackend can be used if no
matching backend could be found.

## _store_backend_factory#if:isinstance(location, StoreBackendBase)/elif:isinstance(location, _basestring)/call:obj.configure {lead}
The store backend is configured with the extra named parameters,
some of them are specific to the underlying store backend.

## _get_func_fullname {doc}
Compute the part of part associated with a function.

## _build_func_identifier {doc}
Build a roughly unique identifier for the cached function.

## _build_func_identifier#return {lead}
We reuse historical fs-like way of building a function identifier

## _format_load_msg {doc}
 Helper function to format the message when loading the results.
    

## _FUNCTION_HASHES {lead}
An in-memory store to avoid looking at the disk-based function
source code to check if a function definition has changed

## MemorizedResult {lead}
\##############################################################################
class `MemorizedResult`
\##############################################################################

## MemorizedResult {doc}
Object representing a cached value.

    Attributes
    ----------
    location: str
        The location of joblib cache. Depends on the store backend used.

    func: function or str
        function whose output is cached. The string case is intended only for
        instanciation based on the output of repr() on another instance.
        (namely eval(repr(memorized_instance)) works).

    argument_hash: str
        hash of the function arguments.

    backend: str
        Type of store backend for reading/writing cache files.
        Default is 'local'.

    mmap_mode: {None, 'r+', 'r', 'w+', 'c'}
        The memmapping mode used when loading from cache numpy arrays. See
        numpy.load for the meaning of the different values.

    verbose: int
        verbosity level (0 means no message).

    timestamp, metadata: string
        for internal use only.
    

## MemorizedResult.get {doc}
Read value from cache and return it.

## MemorizedResult.get#try/except:(ValueError, KeyError)/assign:new_exc {lead}
KeyError is expected under Python 2.7, ValueError under Python 3

## MemorizedResult.clear {doc}
Clear value from cache

## NotMemorizedResult {doc}
Class representing an arbitrary value.

    This class is a replacement for MemorizedResult when there is no cache.
    

## NotMemorizedResult.__getstate__ {lead}
__getstate__ and __setstate__ are required because of __slots__

## NotMemorizedFunc {lead}
\##############################################################################
class `NotMemorizedFunc`
\##############################################################################

## NotMemorizedFunc {doc}
No-op object decorating a function.

    This class replaces MemorizedFunc when there is no cache. It provides an
    identical API but does not write anything on disk.

    Attributes
    ----------
    func: callable
        Original undecorated function.
    

## NotMemorizedFunc.__init__ {lead}
Should be a light as possible (for speed)

## NotMemorizedFunc.clear#pass {lead}
Argument "warn" is for compatibility with MemorizedFunc.clear

## MemorizedFunc {lead}
\##############################################################################
class `MemorizedFunc`
\##############################################################################

## MemorizedFunc {doc}
Callable object decorating a function for caching its return value
    each time it is called.

    Methods are provided to inspect the cache or clean it.

    Attributes
    ----------
    func: callable
        The original, undecorated, function.

    location: string
        The location of joblib cache. Depends on the store backend used.

    backend: str
        Type of store backend for reading/writing cache files.
        Default is 'local', in which case the location is the path to a
        disk storage.

    ignore: list or None
        List of variable names to ignore when choosing whether to
        recompute.

    mmap_mode: {None, 'r+', 'r', 'w+', 'c'}
        The memmapping mode used when loading from cache
        numpy arrays. See numpy.load for the meaning of the different
        values.

    compress: boolean, or integer
        Whether to zip the stored data on disk. If an integer is
        given, it should be between 1 and 9, and sets the amount
        of compression. Note that compressed arrays cannot be
        read by memmapping.

    verbose: int, optional
        The verbosity flag, controls messages that are issued as
        the function is evaluated.
    

## MemorizedFunc.__init__ {lead}
------------------------------------------------------------------------
Public interface
------------------------------------------------------------------------

## MemorizedFunc.store_backend {lead}
retrieve store object from backend type and location.

## MemorizedFunc.__init__#if:self.store_backend is not None/call:self.store_backend. store_cached_func_code {lead}
Create func directory on demand.

## MemorizedFunc.__init__#if:inspect.isfunction(func)/assign:doc~2 {lead}
Remove blank line

## MemorizedFunc.__init__#if:inspect.isfunction(func)/assign:doc~3 {lead}
Strip backspace-overprints for compatibility with autodoc

## MemorizedFunc.__init__#if:inspect.isfunction(func)/else/assign:doc {lead}
Pydoc does a poor job on other objects

## MemorizedFunc._cached_call {doc}
Call wrapped function and cache result, or read cache if available.

        This function returns the wrapped function output and some metadata.

        Arguments:
        ----------

        args, kwargs: list and dict
            input arguments for wrapped function

        shelving: bool
            True when called via the call_and_shelve function.


        Returns
        -------
        output: value or tuple or None
            Output of the wrapped function.
            If shelving is True and the call has been already cached,
            output is None.

        argument_hash: string
            Hash of function arguments.

        metadata: dict
            Some metadata about wrapped function call (see _persist_input()).
        

## MemorizedFunc._cached_call#assign:must_call {lead}
Wether or not the memorized function must be called

## MemorizedFunc._cached_call#if:not (self._check_previous_func_code(stacklevel=4) and self.store_backend.contains_item([func_id, args_id])) {lead}
FIXME: The statements below should be try/excepted
Compare the function code with the previous to see if the
function code has changed

## MemorizedFunc._cached_call#if:not (self._check_previous_func_code(stacklevel=4) and self.store_backend.contains_item([func_id, args_id]))/else/try/if:not shelving/assign:out {lead}
When shelving, we do not need to load the output

## MemorizedFunc._cached_call#if:not (self._check_previous_func_code(stacklevel=4) and self.store_backend.contains_item([func_id, args_id]))/else/try/except:Exception/assign:_, signature {lead}
XXX: Should use an exception logger

## MemorizedFunc._cached_call#if:must_call/if:self.mmap_mode is not None/if:self._verbose {lead}
Memmap the output at the first call to be consistent with
later calls

## MemorizedFunc.call_and_shelve {doc}
Call wrapped function, cache result and return a reference.

        This method returns a reference to the cached result instead of the
        result itself. The reference object is small and pickeable, allowing
        to send or store it easily. Call .get() on reference object to get
        result.

        Returns
        -------
        cached_result: MemorizedResult or NotMemorizedResult
            reference to the value returned by the wrapped function. The
            class "NotMemorizedResult" is used when there is no cache
            activated (e.g. location=None in Memory).
        

## MemorizedFunc.__getstate__ {doc}
 We don't store the timestamp when pickling, to avoid the hash
            depending from it.
        

## MemorizedFunc._get_argument_hash {lead}
------------------------------------------------------------------------
Private interface
------------------------------------------------------------------------

## MemorizedFunc._get_output_identifiers {doc}
Return the func identifier and input parameter hash of a result.

## MemorizedFunc._hash_func {doc}
Hash a function to key the online cache

## MemorizedFunc._write_func_code {doc}
 Write the function code and the filename to a file.
        

## MemorizedFunc._write_func_code#assign:func_id {lead}
We store the first line because the filename and the function
name is not always enough to identify a function: people
sometimes have several functions named the same way in a
file. This is bad practice, but joblib should be robust to bad
practice.

## MemorizedFunc._write_func_code#assign:is_named_callable {lead}
Also store in the in-memory store of function hashes

## MemorizedFunc._write_func_code#if:is_named_callable/assign:func_hash {lead}
Don't do this for lambda functions or strange callable
objects, as it ends up being too fragile

## MemorizedFunc._write_func_code#if:is_named_callable/try/except:TypeError/pass {lead}
Some callable are not hashable

## MemorizedFunc._check_previous_func_code {doc}

            stacklevel is the depth a which this function is called, to
            issue useful warnings to the user.
        

## MemorizedFunc._check_previous_func_code#try~1 {lead}
First check if our function is in the in-memory store.
Using the in-memory store not only makes things faster, but it
also renders us robust to variations of the files when the
in-memory version of the code does not vary

## MemorizedFunc._check_previous_func_code#try~1/if:self.func in _FUNCTION_HASHES/assign:func_hash {lead}
We use as an identifier the id of the function and its
hash. This is more likely to falsely change than have hash
collisions, thus we are on the safe side.

## MemorizedFunc._check_previous_func_code#try~1/except:TypeError/pass {lead}
Some callables are not hashable

## MemorizedFunc._check_previous_func_code#assign:func_code, source_file, first_line {lead}
Here, we go through some effort to be robust to dynamically
changing code and collision. We cannot inspect.getsource
because it is not reliable when using IPython's magic "%run".

## MemorizedFunc._check_previous_func_code#try~2/except:(IOError, OSError) {trail}
some backend can also raise OSError

## MemorizedFunc._check_previous_func_code#assign:_, func_name {lead}
We have differing code, is this because we are referring to
different functions, or because the function we are referring to has
changed?

## MemorizedFunc._check_previous_func_code#if:not old_first_line == first_line and source_file is not None {lead}
Fetch the code at the old location and compare it. If it is the
same than the code store, we have a collision: the code in the
file has not changed, but the name we have is pointing to a new
code block.

## MemorizedFunc._check_previous_func_code#if:self._verbose > 10 {lead}
The function has changed, wipe the cache directory.
XXX: Should be using warnings, and giving stacklevel

## MemorizedFunc.clear {doc}
Empty the function's cache.

## MemorizedFunc.call {doc}
 Force the execution of the function with the given arguments and
            persist the output values.
        

## MemorizedFunc._persist_input {doc}
 Save a small summary of the call using json format in the
            output directory.

            output_dir: string
                directory where to write metadata.

            duration: float
                time taken by hashing input arguments, calling the wrapped
                function and persisting its output.

            args, kwargs: list and dict
                input arguments for wrapped function

            this_duration_limit: float
                Max execution time for this function before issuing a warning.
        

## MemorizedFunc._persist_input#assign:metadata {lead}
This can fail due to race-conditions with multiple
concurrent joblibs removing the file or the directory

## MemorizedFunc._persist_input#if:this_duration > this_duration_limit/call:warnings.warn {lead}
This persistence should be fast. It will not be if repr() takes
time and its output is large, because json.dump will have to
write a large file. This should not be an issue with numpy arrays
for which repr() always output a short representation, but can
be with complex dictionaries. Fixing the problem should be a
matter of replacing repr() above by something smarter.

## MemorizedFunc.__repr__ {lead~1}
XXX: Need a method to check if results are available.

## MemorizedFunc.__repr__ {lead~2}
------------------------------------------------------------------------
Private `object` interface
------------------------------------------------------------------------

## Memory {lead}
\##############################################################################
class `Memory`
\##############################################################################

## Memory {doc}
 A context object for caching a function's return value each time it
        is called with the same input arguments.

        All values are cached on the filesystem, in a deep directory
        structure.

        Read more in the :ref:`User Guide <memory>`.

        Parameters
        ----------
        location: str or None
            The path of the base directory to use as a data store
            or None. If None is given, no caching is done and
            the Memory object is completely transparent. This option
            replaces cachedir since version 0.12.

        backend: str, optional
            Type of store backend for reading/writing cache files.
            Default: 'local'.
            The 'local' backend is using regular filesystem operations to
            manipulate data (open, mv, etc) in the backend.

        cachedir: str or None, optional

            .. deprecated: 0.12
                'cachedir' has been deprecated in 0.12 and will be
                removed in 0.14. Use the 'location' parameter instead.

        mmap_mode: {None, 'r+', 'r', 'w+', 'c'}, optional
            The memmapping mode used when loading from cache
            numpy arrays. See numpy.load for the meaning of the
            arguments.

        compress: boolean, or integer, optional
            Whether to zip the stored data on disk. If an integer is
            given, it should be between 1 and 9, and sets the amount
            of compression. Note that compressed arrays cannot be
            read by memmapping.

        verbose: int, optional
            Verbosity flag, controls the debug messages that are issued
            as functions are evaluated.

        bytes_limit: int, optional
            Limit in bytes of the size of the cache.

        backend_options: dict, optional
            Contains a dictionnary of named parameters used to configure
            the store backend.
    

## Memory.__init__ {lead}
------------------------------------------------------------------------
Public interface
------------------------------------------------------------------------

## Memory.__init__#call:Logger.__init__ {lead}
XXX: Bad explanation of the None value of cachedir

## Memory.cache {doc}
 Decorates the given function func to only compute its return
            value for input arguments not cached on disk.

            Parameters
            ----------
            func: callable, optional
                The function to be decorated
            ignore: list of strings
                A list of arguments name to ignore in the hashing
            verbose: integer, optional
                The verbosity mode of the function. By default that
                of the memory object is used.
            mmap_mode: {None, 'r+', 'r', 'w+', 'c'}, optional
                The memmapping mode used when loading from cache
                numpy arrays. See numpy.load for the meaning of the
                arguments. By default that of the memory object is used.

            Returns
            -------
            decorated_func: MemorizedFunc object
                The returned object is a MemorizedFunc object, that is
                callable (behaves like a function), but offers extra
                methods for cache lookup and management. See the
                documentation for :class:`joblib.memory.MemorizedFunc`.
        

## Memory.cache#if:func is None/return {lead}
Partial application, to be able to specify extra keyword
arguments in decorators

## Memory.clear {doc}
 Erase the complete cache directory.
        

## Memory.reduce_size {doc}
Remove cache elements to make cache size fit in ``bytes_limit``.

## Memory.eval {doc}
 Eval function func with arguments `*args` and `**kwargs`,
            in the context of the memory.

            This method works similarly to the builtin `apply`, except
            that the function is called only if the cache is not
            up to date.

        

## Memory.__repr__ {lead}
------------------------------------------------------------------------
Private `object` interface
------------------------------------------------------------------------

## Memory.__getstate__ {doc}
 We don't store the timestamp when pickling, to avoid the hash
            depending from it.
        
