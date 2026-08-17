---
style: numpy
---

## <module> {doc}
Numpy pickle compatibility functions.

## hex_str {doc}
Convert an int to an hexadecimal string.

## read_zfile {doc}
Read the z-file and return the content as a string.

    Z-files are raw data compressed with zlib used internally by joblib
    for persistence. Backward compatibility is not guaranteed. Do not
    use for external purposes.
    

## read_zfile#assign:next_byte {lead}
With python2 and joblib version <= 0.8.4 compressed pickle header is one
character wider so we need to ignore an additional space if present.
Note: the first byte of the zlib data is guaranteed not to be a
space according to
https://tools.ietf.org/html/rfc6713#section-2.1

## read_zfile#if:next_byte != b' '/call:file_handle.seek {lead}
The zlib compressed data has started and we need to go back
one byte

## read_zfile#assign:data {lead}
We use the known length of the data to tell Zlib the size of the
buffer to allocate.

## write_zfile {doc}
Write the data in the given file as a Z-file.

    Z-files are raw data compressed with zlib used internally by joblib
    for persistence. Backward compatibility is not guarantied. Do not
    use for external purposes.
    

## write_zfile#call:file_handle.write~2 {lead}
Store the length of the data

## NDArrayWrapper {lead}
\##############################################################################
Utility objects for persistence.

## NDArrayWrapper {doc}
An object to be persisted instead of numpy arrays.

    The only thing this object does, is to carry the filename in which
    the array has been persisted, and the array subclass.
    

## NDArrayWrapper.__init__ {doc}
Constructor. Store the useful information for later.

## NDArrayWrapper.read {doc}
Reconstruct the array.

## NDArrayWrapper.read#assign:allow_mmap {lead}
Load the array from the disk
use getattr instead of self.allow_mmap to ensure backward compat
with NDArrayWrapper instances pickled with joblib < 0.9.0

## NDArrayWrapper.read#if:hasattr(array, '__array_prepare__') and self.subclass not in (unpickler.np.ndarray, unpickler.np.memmap) {lead}
Reconstruct subclasses. This does not work with old
versions of numpy

## NDArrayWrapper.read#if:hasattr(array, '__array_prepare__') and self.subclass not in (unpickler.np.ndarray, unpickler.np.memmap)/assign:new_array {lead}
We need to reconstruct another subclass

## ZNDArrayWrapper {doc}
An object to be persisted instead of numpy arrays.

    This object store the Zfile filename in which
    the data array has been persisted, and the meta information to
    retrieve it.
    The reason that we store the raw buffer data of the array and
    the meta information, rather than array representation routine
    (tostring) is that it enables us to use completely the strided
    model to avoid memory copies (a and a.T store as fast). In
    addition saving the heavy information separately can avoid
    creating large temporary buffers when unpickling data with
    large arrays.
    

## ZNDArrayWrapper.__init__ {doc}
Constructor. Store the useful information for later.

## ZNDArrayWrapper.read {doc}
Reconstruct the array from the meta-information and the z-file.

## ZNDArrayWrapper.read#assign:filename {lead}
Here we a simply reproducing the unpickling mechanism for numpy
arrays

## ZipNumpyUnpickler {doc}
A subclass of the Unpickler to unpickle our numpy pickles.

## ZipNumpyUnpickler.__init__ {doc}
Constructor.

## ZipNumpyUnpickler.load_build {doc}
Set the state of a newly created object.

        We capture it to replace our place-holder objects,
        NDArrayWrapper, by the array we are interested in. We
        replace them directly in the stack of pickler.
        

## ZipNumpyUnpickler#if:PY3_OR_LATER {lead}
Be careful to register our new method.

## load_compatibility {doc}
Reconstruct a Python object from a file persisted with joblib.dump.

    This function ensures the compatibility with joblib old persistence format
    (<= 0.9.3).

    Parameters
    -----------
    filename: string
        The name of the file from which to load the object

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
    dump.
    

## load_compatibility#with:open(filename, 'rb')/assign:unpickler {lead}
We are careful to open the file handle early and keep it open to
avoid race-conditions on renames. That said, if data is stored in
companion files, moving the directory will create a race when
joblib tries to access the companion files.

## load_compatibility#with:open(filename, 'rb')/try/except:UnicodeDecodeError/if:PY3_OR_LATER {lead}
More user-friendly error message
