---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## NotifierMixin._add_listener {doc}

        Add an object to the list of listeners to notify of changes to this
        object.  This adds a weakref to the list of listeners that is
        removed from the listeners list when the listener has no other
        references to it.
        

## NotifierMixin._remove_listener {doc}

        Removes the specified listener from the listeners list.  This relies
        on object identity (i.e. the ``is`` operator).
        

## NotifierMixin._notify {doc}

        Notify all listeners of some particular state change by calling their
        ``_update_<notification>`` method with the given ``*args`` and
        ``**kwargs``.

        The notification does not by default include the object that actually
        changed (``self``), but it certainly may if required.
        

## NotifierMixin._notify#for:listener in self._listeners.valuerefs()/assign:listener {lead}
Use valuerefs instead of itervaluerefs; see
https://github.com/astropy/astropy/issues/4015

## NotifierMixin._notify#for:listener in self._listeners.valuerefs()/assign:listener {trail}
dereference weakref

## NotifierMixin.__getstate__ {doc}

        Exclude listeners when saving the listener's state, since they may be
        ephemeral.
        

## NotifierMixin.__getstate__#try {lead}
TODO: This hasn't come up often, but if anyone needs to pickle HDU
objects it will be necessary when HDU objects' states are restored to
re-register themselves as listeners on their new column instances.

## NotifierMixin.__getstate__#try/except:AttributeError/assign:state {lead}
Chances are the super object doesn't have a getstate

## itersubclasses#try/except:TypeError {trail}
fails only when cls is type

## ignore_sigint {doc}

    This decorator registers a custom SIGINT handler to catch and ignore SIGINT
    until the wrapped function is completed.
    

## ignore_sigint.wrapped#assign:curr_thread {lead}
Get the name of the current thread and determine if this is a single
threaded application

## ignore_sigint.wrapped#if:single_thread {lead}
Define new signal interput handler

## ignore_sigint.wrapped#if:single_thread/assign:old_handler {lead}
Install new handler

## pairwise {doc}
Return the items of an iterable paired with its next item.

    Ex: s -> (s0,s1), (s1,s2), (s2,s3), ....
    

## pairwise#for:_ in b/break {lead}
Just a little trick to advance b without having to catch
StopIter if b happens to be empty

## decode_ascii#if:isinstance(s, bytes)/elif:isinstance(s, np.ndarray) and issubclass(s.dtype.type, np.bytes_)/if:s.size == 0 {lead}
np.char.encode/decode annoyingly don't preserve the type of the
array, hence the view() call
It also doesn't necessarily preserve widths of the strings,
hence the astype()

## decode_ascii#if:isinstance(s, bytes)/elif:isinstance(s, np.ndarray) and issubclass(s.dtype.type, np.bytes_)/if:s.size == 0/assign:dt {lead}
Numpy apparently also has a bug that if a string array is
empty calling np.char.decode on it returns an empty float64
array wth

## decode_ascii#if:isinstance(s, bytes)/elif:isinstance(s, np.ndarray) and not issubclass(s.dtype.type, np.str_)/raise:TypeError {lead}
Don't silently pass through on non-string arrays; we don't want
to hide errors where things that are not stringy are attempting
to be decoded

## isreadable {doc}

    Returns True if the file-like object can be read from.  This is a common-
    sense approximation of io.IOBase.readable.
    

## isreadable#if:hasattr(f, 'closed') and f.closed/raise:ValueError {lead}
This mimics the behavior of io.IOBase.readable

## isreadable#return {lead}
Not closed, has a 'read()' method, and either has no known mode or a
readable mode--should be good enough to assume 'readable'

## iswritable {doc}

    Returns True if the file-like object can be written to.  This is a common-
    sense approximation of io.IOBase.writable.
    

## iswritable#if:hasattr(f, 'closed') and f.closed/raise:ValueError {lead}
This mimics the behavior of io.IOBase.writable

## iswritable#return {lead}
Note closed, has a 'write()' method, and either has no known mode or a
mode that supports writing--should be good enough to assume 'writable'

## isfile {doc}

    Returns True if the given object represents an OS-level file (that is,
    ``isinstance(f, file)``).

    On Python 3 this also returns True if the given object is higher level
    wrapper on top of a FileIO object, such as a TextIOWrapper.
    

## fileobj_name {doc}

    Returns the 'name' of file-like object *f*, if it has anything that could be
    called its name.  Otherwise f's class or type is returned.  If f is a
    string f itself is returned.
    

## fileobj_name#if:isinstance(f, (str, bytes))/elif:isinstance(f, gzip.GzipFile)/return {lead}
The .name attribute on GzipFiles does not always represent the name
of the file being read/written--it can also represent the original
name of the file being compressed
See the documentation at
https://docs.python.org/3/library/gzip.html#gzip.GzipFile
As such, for gzip files only return the name of the underlying
fileobj, if it exists

## fileobj_closed {doc}

    Returns True if the given file-like object is closed or if *f* is a string
    (and assumed to be a pathname).

    Returns False for all other types of objects, under the assumption that
    they are file-like objects with no sense of a 'closed' state.
    

## fileobj_mode {doc}

    Returns the 'mode' string of a file-like object if such a thing exists.
    Otherwise returns None.
    

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode') {lead~1}
Go from most to least specific--for example gzip objects have a 'mode'
attribute, but it's not analogous to the file.mode attribute

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode') {lead~2}
gzip.GzipFile -like

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode')/elif:hasattr(f, 'fileobj_mode') {lead}
astropy.io.fits._File -like, doesn't need additional checks because it's
already validated

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode')/elif:hasattr(f, 'fp') and hasattr(f.fp, 'mode') {lead}
PIL-Image -like investigate the fp (filebuffer)

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode')/elif:hasattr(f, 'mode') {lead}
FILEIO -like (normal open(...)), keep as is.

## fileobj_mode#if:hasattr(f, 'fileobj') and hasattr(f.fileobj, 'mode')/else {lead}
Doesn't look like a file-like object, for example strings, urls or paths.

## _fileobj_normalize_mode {doc}
Takes care of some corner cases in Python where the mode string
    is either oddly formatted or does not truly represent the file mode.
    

## _fileobj_normalize_mode#if:isinstance(f, gzip.GzipFile) {lead}
Special case: Gzip modes:

## _fileobj_normalize_mode#if:isinstance(f, gzip.GzipFile)/if:mode == gzip.READ {lead}
GzipFiles can be either readonly or writeonly

## _fileobj_normalize_mode#if:isinstance(f, gzip.GzipFile)/if:mode == gzip.READ/else/return {trail}
This shouldn't happen?

## _fileobj_normalize_mode#if:'+' in mode {lead}
Sometimes Python can produce modes like 'r+b' which will be normalized
here to 'rb+'

## fileobj_is_binary {doc}

    Returns True if the give file or file-like object has a file open in binary
    mode.  When in doubt, returns True by default.
    

## fileobj_is_binary#if:hasattr(f, 'binary') {lead}
This is kind of a hack for this to work correctly with _File objects,
which, for the time being, are *always* binary

## fill {doc}

    Like :func:`textwrap.wrap` but preserves existing paragraphs which
    :func:`textwrap.wrap` does not otherwise handle well.  Also handles section
    headers.
    

## CHUNKED_FROMFILE {lead}
On MacOS X 10.8 and earlier, there is a bug that causes numpy.fromfile to
fail when reading over 2Gb of data. If we detect these versions of MacOS X,
we can instead read the data in chunks. To avoid performance penalties at
import time, we defer the setting of this global variable until the first
time it is needed.

## _array_from_file {doc}
Create a numpy array from a file or a file-like object.

## _array_from_file#if:isfile(infile)/if:CHUNKED_FROMFILE/assign:chunk_size/arg:1024 ** 3 / dtype.itemsize {trail}
1Gb to be safe

## _array_from_file#if:isfile(infile)/else/assign:read_size {lead}
treat as file-like object with "read" method; this includes gzip file
objects, because numpy.fromfile just reads the compressed bytes from
their underlying file object, instead of the decompressed bytes

## _array_from_file#if:isfile(infile)/else/assign:array~2 {lead}
copy is needed because np.frombuffer returns a read-only view of the
underlying buffer

## _array_to_file {doc}

    Write a numpy array to a file or a file-like object.

    Parameters
    ----------
    arr : ndarray
        The Numpy array to write.
    outfile : file-like
        A file-like object such as a Python file object, an `io.BytesIO`, or
        anything else with a ``write`` method.  The file object must support
        the buffer interface in its ``write``.

    If writing directly to an on-disk file this delegates directly to
    `ndarray.tofile`.  Otherwise a slower Python implementation is used.
    

## _array_to_file#if:sys.platform == 'darwin' and arr.nbytes >= _OSX_WRITE_LIMIT + 1 and arr.nbytes % 4096 == 0 {lead}
Implements a workaround for a bug deep in OSX's stdlib file writing
functions; on 64-bit OSX it is not possible to correctly write a number
of bytes greater than 2 ** 32 and divisible by 4096 (or possibly 8192--
whatever the default blocksize for the filesystem is).
This issue should have a workaround in Numpy too, but hasn't been
implemented there yet: https://github.com/astropy/astropy/issues/839

Apparently Windows has its own fwrite bug:
https://github.com/numpy/numpy/issues/2256

## _array_to_file#if:sys.platform == 'darwin' and arr.nbytes >= _OSX_WRITE_LIMIT + 1 and arr.nbytes % 4096 == 0/assign:chunksize {lead}
chunksize is a count of elements in the array, not bytes

## _array_to_file#if:sys.platform == 'darwin' and arr.nbytes >= _OSX_WRITE_LIMIT + 1 and arr.nbytes % 4096 == 0/else/return {lead}
Just pass the whole array to the write routine

## _array_to_file#assign:idx {lead}
Write one chunk at a time for systems whose fwrite chokes on large
writes.

## _array_to_file_like {doc}

    Write a `~numpy.ndarray` to a file-like object (which is not supported by
    `numpy.ndarray.tofile`).
    

## _array_to_file_like#if:len(arr) == 0 {lead}
If the array is empty, we can simply take a shortcut and return since
there is nothing to write.

## _array_to_file_like#if:arr.flags.contiguous/try {lead}
It suffices to just pass the underlying buffer directly to the
fileobj's write (assuming it supports the buffer interface). If
it does not have the buffer interface, a TypeError should be returned
in which case we can fall back to the other methods.

## _array_to_file_like#if:hasattr(np, 'nditer')/for:item in np.nditer(arr, order='C') {lead}
nditer version for non-contiguous arrays

## _array_to_file_like#if:hasattr(np, 'nditer')/else/assign:byteorder {lead}
Slower version for Numpy versions without nditer;
The problem with flatiter is it doesn't preserve the original
byteorder

## _write_string {doc}

    Write a string to a file, encoding to ASCII if the file is open in binary
    mode, or decoding if the file is open in text mode.
    

## _write_string#assign:binmode {lead}
Assume if the file object doesn't have a specific mode, that the mode is
binary

## _convert_array {doc}

    Converts an array to a new dtype--if the itemsize of the new dtype is
    the same as the old dtype and both types are not numeric, a view is
    returned.  Otherwise a new array must be created.
    

## _convert_array#if:array.dtype == dtype/elif:array.dtype.itemsize == dtype.itemsize and not (np.issubdtype(array.dtype, np.number) and np.issubdtype(dtype, np.number))/return {lead}
Includes a special case when both dtypes are at least numeric to
account for old Trac ticket 218 (now inaccessible).

## _pseudo_zero {doc}

    Given a numpy dtype, finds its "zero" point, which is exactly in the
    middle of its range.
    

## _pseudo_zero#if:dtype.kind == 'i' and dtype.itemsize == 1 {lead}
special case for int8

## _str_to_num {doc}
Converts a given string to either an int or a float if necessary.

## _str_to_num#try/except:ValueError/assign:num {lead}
If this fails then an exception should be raised anyways

## _words_group {doc}

    Split a long string into parts where each part is no longer than ``strlen``
    and no word is cut into two pieces.  But if there are any single words
    which are longer than ``strlen``, then they will be split in the middle of
    the word.
    

## _words_group#assign:arr {lead}
appending one blank at the end always ensures that the "last" blank
is beyond the end of the string

## _words_group#assign:blank_loc {lead}
locations of the blanks

## _words_group#while:True/if:offset <= xoffset {lead}
check for one word longer than strlen, break in the middle

## _words_group#while:True/call:words.append {lead}
collect the pieces in a list

## _tmp_name {doc}

    Create a temporary file name which should not already exist.  Use the
    directory of the input file as the base name of the mkstemp() output.
    

## _get_array_mmap {doc}

    If the array has an mmap.mmap at base of its base chain, return the mmap
    object; otherwise return None.
    

## _extract_number {doc}

    Attempts to extract an integer number from the given value. If the
    extraction fails, the value of the 'default' argument is returned.
    

## _extract_number#try/return {lead}
The _str_to_num method converts the value to string/float
so we need to perform one additional conversion to int on top

## get_testdata_filepath {doc}

    Return a string representing the path to the file requested from the
    io.fits test data set.

    .. versionadded:: 2.0.3

    Parameters
    ----------
    filename : str
        The filename of the test data file.

    Returns
    -------
    filepath : str
        The path to the requested file.
    

## _rstrip_inplace {doc}

    Performs an in-place rstrip operation on string arrays. This is necessary
    since the built-in `np.char.rstrip` in Numpy does not perform an in-place
    calculation.
    

## _rstrip_inplace#assign:dt {lead}
The following implementation convert the string to unsigned integers of
the right length. Trailing spaces (which are represented as 32) are then
converted to null characters (represented as zeros). To avoid creating
large temporary mask arrays, we loop over chunks (attempting to do that
on a 1-D version of the array; large memory may still be needed in the
unlikely case that a string array has small first dimension and cannot
be represented as a contiguous 1-D array in memory).

## _rstrip_inplace#assign:bpc {lead}
View the array as appropriate integers. The last dimension will
equal the number of characters in each string.

## _rstrip_inplace#assign:bufsize {lead}
For optimal speed, work in chunks of the internal ufunc buffer size.

## _rstrip_inplace#if:b.ndim > 2 {lead}
Attempt to have the strings as a 1-D array to give the chunk known size.
Note: the code will work if this fails; the chunks will just be larger.

## _rstrip_inplace#if:b.ndim > 2/try/except:AttributeError {trail}
can occur for non-contiguous arrays

## _rstrip_inplace#for:j in range(0, b.shape[0], bufsize)/assign:mask {lead}
Mask which will tell whether we're in a sequence of trailing spaces.

## _rstrip_inplace#for:j in range(0, b.shape[0], bufsize)/for:i in range(-1, -c.shape[-1], -1) {lead}
Loop over the characters in the strings, in reverse order. We process
the i-th character of all strings in the chunk at the same time. If
the character is 32, this corresponds to a space, and we then change
this to 0. We then construct a new mask to find rows where the
i-th character is 0 (null) and the i-1-th is 32 (space) and repeat.

## _is_dask_array {doc}
Check whether data is a dask array.

    We avoid importing dask unless it is likely it is a dask array,
    so that non-dask code is not slowed down.
    

## _is_dask_array#try/except:ImportError/return {lead}
If we cannot import dask, surely this cannot be a
dask array!
