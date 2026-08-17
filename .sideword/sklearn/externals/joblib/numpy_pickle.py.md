---
style: numpy
---

## <module> {doc}
Utilities for fast persistence of big data, with optional compression.

## <module>#import:pickle {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## <module>#import:.numpy_pickle_compat~3 {lead}
For compatibility with old versions of joblib, we need ZNDArrayWrapper
to be visible in the current namespace.
Explicitly skipping next line from flake8 as it triggers an F401 warning
which we don't care.

## <module>#call:register_compressor~1 {lead}
Register supported compressors

## NumpyArrayWrapper {lead}
\##############################################################################
Utility objects for persistence.

## NumpyArrayWrapper {doc}
An object to be persisted instead of numpy arrays.

    This object is used to hack into the pickle machinery and read numpy
    array data from our custom persistence format.
    More precisely, this object is used for:
    * carrying the information of the persisted array: subclass, shape, order,
    dtype. Those ndarray metadata are used to correctly reconstruct the array
    with low level numpy functions.
    * determining if memmap is allowed on the array.
    * reading the array bytes from a file.
    * reading the array using memorymap from a file.
    * writing the array bytes to a file.

    Attributes
    ----------
    subclass: numpy.ndarray subclass
        Determine the subclass of the wrapped array.
    shape: numpy.ndarray shape
        Determine the shape of the wrapped array.
    order: {'C', 'F'}
        Determine the order of wrapped array data. 'C' is for C order, 'F' is
        for fortran order.
    dtype: numpy.ndarray dtype
        Determine the data type of the wrapped array.
    allow_mmap: bool
        Determine if memory mapping is allowed on the wrapped array.
        Default: False.
    

## NumpyArrayWrapper.__init__ {doc}
Constructor. Store the useful information for later.

## NumpyArrayWrapper.write_array {doc}
Write array bytes to pickler file handle.

        This function is an adaptation of the numpy write_array function
        available in version 1.10.1 in numpy/lib/format.py.
        

## NumpyArrayWrapper.write_array#assign:buffersize {lead}
Set buffer size to 16 MiB to hide the Python loop overhead.

## NumpyArrayWrapper.write_array#if:array.dtype.hasobject/call:pickle.dump {lead}
We contain Python objects so we cannot write out the data
directly. Instead, we will pickle it out with version 2 of the
pickle protocol.

## NumpyArrayWrapper.read_array {doc}
Read array from unpickler file handle.

        This function is an adaptation of the numpy read_array function
        available in version 1.10.1 in numpy/lib/format.py.
        

## NumpyArrayWrapper.read_array#if:self.dtype.hasobject {lead}
Now read the actual data.

## NumpyArrayWrapper.read_array#if:self.dtype.hasobject/assign:array {lead}
The array contained Python objects. We need to unpickle the data.

## NumpyArrayWrapper.read_array#if:self.dtype.hasobject/else/if:not PY3_OR_LATER and unpickler.np.compat.isfileobj(unpickler.file_handle)/assign:array {lead}
In python 2, gzip.GzipFile is considered as a file so one
can use numpy.fromfile().
For file objects, use np.fromfile function.
This function is faster than the memory-intensive
method below.

## NumpyArrayWrapper.read_array#if:self.dtype.hasobject/else/if:not PY3_OR_LATER and unpickler.np.compat.isfileobj(unpickler.file_handle)/else/assign:max_read_count {lead}
This is not a real file. We have to read it the
memory-intensive way.
crc32 module fails on reads greater than 2 ** 32 bytes,
breaking large reads from gzip streams. Chunk reads to
BUFFER_SIZE bytes to avoid issue and reduce memory overhead
of the read. In non-chunked case count < max_read_count, so
only one read is performed.

## NumpyArrayWrapper.read_mmap {doc}
Read an array using numpy memmap.

## NumpyArrayWrapper.read_mmap#call:unpickler.file_handle.seek {lead}
update the offset so that it corresponds to the end of the read array

## NumpyArrayWrapper.read {doc}
Read the array corresponding to this wrapper.

        Use the unpickler to get all information to correctly read the array.

        Parameters
        ----------
        unpickler: NumpyUnpickler

        Returns
        -------
        array: numpy.ndarray

        

## NumpyArrayWrapper.read#if:unpickler.mmap_mode is not None and self.allow_mmap {lead}
When requested, only use memmap mode if allowed.

## NumpyArrayWrapper.read#if:hasattr(array, '__array_prepare__') and self.subclass not in (unpickler.np.ndarray, unpickler.np.memmap) {lead}
Manage array subclass case

## NumpyArrayWrapper.read#if:hasattr(array, '__array_prepare__') and self.subclass not in (unpickler.np.ndarray, unpickler.np.memmap)/assign:new_array {lead}
We need to reconstruct another subclass

## NumpyPickler {lead}
\##############################################################################
Pickler classes

## NumpyPickler {doc}
A pickler to persist big data efficiently.

    The main features of this object are:
    * persistence of numpy arrays in a single file.
    * optional compression with a special care on avoiding memory copies.

    Attributes
    ----------
    fp: file
        File object handle used for serializing the input object.
    protocol: int, optional
        Pickle protocol used. Default is pickle.DEFAULT_PROTOCOL under
        python 3, pickle.HIGHEST_PROTOCOL otherwise.
    

## NumpyPickler.__init__#if:protocol is None {lead}
By default we want a pickle protocol that only changes with
the major python version and not the minor one

## NumpyPickler.__init__#try {lead}
delayed import of numpy, to avoid tight coupling

## NumpyPickler._create_array_wrapper {doc}
Create and returns a numpy array wrapper from a numpy array.

## NumpyPickler.save {doc}
Subclass the Pickler `save` method.

        This is a total abuse of the Pickler class in order to use the numpy
        persistence function `save` instead of the default pickle
        implementation. The numpy array is replaced by a custom wrapper in the
        pickle persistence stack and the serialized array is written right
        after in the file. Warning: the file produced does not follow the
        pickle format. As such it can not be read with `pickle.load`.
        

## NumpyPickler.save#if:self.np is not None and type(obj) in (self.np.ndarray, self.np.matrix, self.np.memmap)/if:type(obj) is self.np.memmap/assign:obj {lead}
Pickling doesn't work with memmapped arrays

## NumpyPickler.save#if:self.np is not None and type(obj) in (self.np.ndarray, self.np.matrix, self.np.memmap)/assign:wrapper {lead}
The array wrapper is pickled instead of the real array.

## NumpyPickler.save#if:self.np is not None and type(obj) in (self.np.ndarray, self.np.matrix, self.np.memmap)/if:self.proto >= 4 {lead}
A framer was introduced with pickle protocol 4 and we want to
ensure the wrapper object is written before the numpy array
buffer in the pickle file.
See https://www.python.org/dev/peps/pep-3154/#framing to get
more information on the framer behavior.

## NumpyPickler.save#if:self.np is not None and type(obj) in (self.np.ndarray, self.np.matrix, self.np.memmap)/call:wrapper.write_array {lead}
And then array bytes are written right after the wrapper.

## NumpyUnpickler {doc}
A subclass of the Unpickler to unpickle our numpy pickles.

    Attributes
    ----------
    mmap_mode: str
        The memorymap mode to use for reading numpy arrays.
    file_handle: file_like
        File object to unpickle from.
    filename: str
        Name of the file to unpickle from. It should correspond to file_handle.
        This parameter is required when using mmap_mode.
    np: module
        Reference to numpy module if numpy is installed else None.

    

## NumpyUnpickler._dirname {lead}
The next line is for backward compatibility with pickle generated
with joblib versions less than 0.10.

## NumpyUnpickler.filename {lead}
filename is required for numpy mmap mode.

## NumpyUnpickler.load_build {doc}
Called to set the state of a newly created object.

        We capture it to replace our place-holder objects, NDArrayWrapper or
        NumpyArrayWrapper, by the array we are interested in. We
        replace them directly in the stack of pickler.
        NDArrayWrapper is used for backward compatibility with joblib <= 0.9.
        

## NumpyUnpickler.load_build#if:isinstance(self.stack[-1], (NDArrayWrapper, NumpyArrayWrapper)) {lead}
For backward compatibility, we support NDArrayWrapper objects.

## NumpyUnpickler.load_build#if:isinstance(self.stack[-1], (NDArrayWrapper, NumpyArrayWrapper))/if:isinstance(array_wrapper, NDArrayWrapper) {lead}
If any NDArrayWrapper is found, we switch to compatibility mode,
this will be used to raise a DeprecationWarning to the user at
the end of the unpickling.

## NumpyUnpickler#if:PY3_OR_LATER {lead}
Be careful to register our new method.

## dump {lead}
\##############################################################################
Utility functions

## dump {doc}
Persist an arbitrary Python object into one file.

    Read more in the :ref:`User Guide <persistence>`.

    Parameters
    -----------
    value: any Python object
        The object to store to disk.
    filename: str, pathlib.Path, or file object.
        The file object or path of the file in which it is to be stored.
        The compression method corresponding to one of the supported filename
        extensions ('.z', '.gz', '.bz2', '.xz' or '.lzma') will be used
        automatically.
    compress: int from 0 to 9 or bool or 2-tuple, optional
        Optional compression level for the data. 0 or False is no compression.
        Higher value means more compression, but also slower read and
        write times. Using a value of 3 is often a good compromise.
        See the notes for more details.
        If compress is True, the compression level used is 3.
        If compress is a 2-tuple, the first element must correspond to a string
        between supported compressors (e.g 'zlib', 'gzip', 'bz2', 'lzma'
        'xz'), the second element must be an integer from 0 to 9, corresponding
        to the compression level.
    protocol: int, optional
        Pickle protocol, see pickle.dump documentation for more details.
    cache_size: positive int, optional
        This option is deprecated in 0.10 and has no effect.

    Returns
    -------
    filenames: list of strings
        The list of file names in which the data is stored. If
        compress is false, each array is stored in a different file.

    See Also
    --------
    joblib.load : corresponding loader

    Notes
    -----
    Memmapping on load cannot be used for compressed files. Thus
    using compression can significantly slow down loading. In
    addition, compressed files take extra extra memory during
    dump and load.

    

## dump#assign:compress_method {trail}
zlib is the default compression method.

## dump#if:compress is True/assign:compress_level {lead}
By default, if compress is enabled, we want the default compress
level of the compressor.

## dump#if:compress is True/elif:isinstance(compress, tuple)/if:len(compress) != 2 {lead}
a 2-tuple was set in compress

## dump#if:compress is True/elif:isinstance(compress, _basestring)/assign:compress_level {trail}
Use default compress level

## dump#if:compress_method == 'lz4' and lz4 is None and PY3_OR_LATER {lead}
LZ4 compression is only supported and installation checked with
python 3+.

## dump#if:compress_level is not None and compress_level is not False and compress_level not in range(10)/raise:ValueError {lead}
Raising an error if a non valid compress level is given.

## dump#if:compress_method not in _COMPRESSORS/raise:ValueError {lead}
Raising an error if an unsupported compression method is given.

## dump#if:not is_filename and not is_fileobj/raise:ValueError {lead}
People keep inverting arguments, and the resulting error is
incomprehensible

## dump#if:is_filename and not isinstance(compress, tuple)/assign:compress_method {lead~1}
In case no explicit compression was requested using both compression
method and level in a tuple and the filename has an explicit
extension, we select the corresponding compressor.

## dump#if:is_filename and not isinstance(compress, tuple)/assign:compress_method {lead~2}
unset the variable to be sure no compression level is set afterwards.

## dump#if:is_filename and not isinstance(compress, tuple)/if:compress_method in _COMPRESSORS and compress_level == 0/assign:compress_level {lead}
we choose the default compress_level in case it was not given
as an argument (using compress).

## dump#if:cache_size is not None/call:warnings.warn {lead}
Cache size is deprecated starting from version 0.10

## dump#if:is_fileobj {lead}
If the target container is a file object, nothing is returned.

## dump#return {lead}
For compatibility, the list of created filenames (e.g with one element
after 0.10.0) is returned by default.

## _unpickle {doc}
Internal unpickling function.

## _unpickle#assign:unpickler {lead}
We are careful to open the file handle early and keep it open to
avoid race-conditions on renames.
That said, if data is stored in companion files, which can be
the case with the old persistence format, moving the directory
will create a race when joblib tries to access the companion
files.

## _unpickle#try/except:UnicodeDecodeError/if:PY3_OR_LATER {lead}
More user-friendly error message

## _unpickle#try/except:UnicodeDecodeError/raise {lead}
Reraise exception with Python 2

## load {doc}
Reconstruct a Python object from a file persisted with joblib.dump.

    Read more in the :ref:`User Guide <persistence>`.

    Parameters
    -----------
    filename: str, pathlib.Path, or file object.
        The file object or path of the file from which to load the object
    mmap_mode: {None, 'r+', 'r', 'w+', 'c'}, optional
        If not None, the arrays are memory-mapped from the disk. This
        mode has no effect for compressed files. Note that in this
        case the reconstructed object might no longer match exactly
        the originally pickled object.

    Returns
    -------
    result: any Python object
        The object stored in the file.

    See Also
    --------
    joblib.dump : function to save an object

    Notes
    -----

    This function can load numpy array files saved separately during the
    dump. If the mmap_mode argument is given, it is passed to np.load and
    arrays are loaded as memmaps. As a consequence, the reconstructed
    object might not match the original pickled object. Note that if the
    file was saved with compression, the arrays cannot be memmapped.
    

## load#if:hasattr(filename, "read")/else/with:open(filename, 'rb')/with:_read_fileobject(f, filename, mmap_mode)/if:isinstance(fobj, _basestring)/return {lead}
if the returned file object is a string, this means we
try to load a pickle file generated with an version of
Joblib so we load it with joblib compatibility function.
