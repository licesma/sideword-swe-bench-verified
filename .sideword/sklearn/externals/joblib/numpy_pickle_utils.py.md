---
style: numpy
---

## <module> {doc}
Utilities for fast persistence of big data, with optional compression.

## <module>#import:pickle {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## <module>#try~2/import:bz2 {lead}
The python standard library can be built without bz2 so we make bz2
usage optional.
see https://github.com/scikit-learn/scikit-learn/issues/7526 for more
details.

## _IO_BUFFER_SIZE {lead}
Buffer size used in io.BufferedReader and io.BufferedWriter

## _is_raw_file {doc}
Check if fileobj is a raw file object, e.g created with open.

## _get_prefixes_max_len#assign:prefixes~1 {lead}
Compute the max prefix len of registered compressors.

## _detect_compressor {lead}
\##############################################################################
Cache file utilities

## _detect_compressor {doc}
Return the compressor matching fileobj.

    Parameters
    ----------
    fileobj: file object

    Returns
    -------
    str in {'zlib', 'gzip', 'bz2', 'lzma', 'xz', 'compat', 'not-compressed'}
    

## _detect_compressor#assign:max_prefix_len {lead}
Read the magic number in the first bytes of the file.

## _detect_compressor#if:hasattr(fileobj, 'peek')/assign:first_bytes {lead}
Peek allows to read those bytes without moving the cursor in the
file whic.

## _detect_compressor#if:hasattr(fileobj, 'peek')/else/assign:first_bytes {lead}
Fallback to seek if the fileobject is not peekable.

## _buffered_read_file {doc}
Return a buffered version of a read file object.

## _buffered_read_file#if:PY27 and bz2 is not None and isinstance(fobj, bz2.BZ2File)/return {lead}
Python 2.7 doesn't work with BZ2File through a buffer: "no
attribute 'readable'" error.

## _buffered_write_file {doc}
Return a buffered version of a write file object.

## _buffered_write_file#if:PY27 and bz2 is not None and isinstance(fobj, bz2.BZ2File)/return {lead}
Python 2.7 doesn't work with BZ2File through a buffer: no attribute
'writable'.
BZ2File doesn't implement the file object context manager in python 2
so we wrap the fileobj using `closing`.

## _read_fileobject {doc}
Utility function opening the right fileobject from a filename.

    The magic number is used to choose between the type of file object to open:
    * regular file object (default)
    * zlib file object
    * gzip file object
    * bz2 file object
    * lzma file object (for xz and lzma compressor)

    Parameters
    ----------
    fileobj: file object
    compressor: str in {'zlib', 'gzip', 'bz2', 'lzma', 'xz', 'compat',
                        'not-compressed'}
    filename: str
        filename path corresponding to the fileobj parameter.
    mmap_mode: str
        memory map mode that should be used to open the pickle file. This
        parameter is useful to verify that the user is not trying to one with
        compression. Default: None.

    Returns
    -------
        a file like object

    

## _read_fileobject#assign:compressor {lead}
Detect if the fileobj contains compressed data.

## _read_fileobject#if:compressor == 'compat'/call:warnings.warn {lead}
Compatibility with old pickle mode: simply return the input
filename "as-is" and let the compatibility function be called by the
caller.

## _read_fileobject#if:compressor == 'compat'/else/if:compressor in _COMPRESSORS/assign:compressor_wrapper {lead}
based on the compressor detected in the file, we open the
correct decompressor file object, wrapped in a buffer.

## _read_fileobject#if:compressor == 'compat'/else/if:mmap_mode is not None {lead}
Checking if incompatible load parameters with the type of file:
mmap_mode cannot be used with compressed file or in memory buffers
such as io.BytesIO.

## _write_fileobject {doc}
Return the right compressor file object in write mode.

## BUFFER_SIZE {lead}
Utility functions/variables from numpy required for writing arrays.
We need at least the functions introduced in version 1.9 of numpy. Here,
we use the ones from numpy 1.10.2.

## BUFFER_SIZE {trail}
size of buffer for reading npz files in bytes

## _read_bytes {doc}
Read from file-like object until size bytes are read.

    Raises ValueError if not EOF is encountered before size bytes are read.
    Non-blocking objects only supported if they derive from io objects.

    Required as e.g. ZipExtFile in python 2.6 can return less data than
    requested.

    This function was taken from numpy/lib/format.py in version 1.10.2.

    Parameters
    ----------
    fp: file-like object
    size: int
    error_template: str

    Returns
    -------
    a bytes object
        The data read in bytes.

    

## _read_bytes#while:True/try {lead}
io files (default in python3) return None or raise on
would-block, python2 file will truncate, probably nothing can be
done about that.  note that regular files can't be non-blocking
