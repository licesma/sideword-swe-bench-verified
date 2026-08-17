---
style: numpy
---

## <module> {doc}
Utilities for fast persistence of big data, with optional compression.

## <module>#import:pickle {lead}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
Copyright (c) 2009 Gael Varoquaux
License: BSD Style, 3 clauses.

## <module>#try~4/import:bz2 {lead}
The python standard library can be built without bz2 so we make bz2
usage optional.
see https://github.com/scikit-learn/scikit-learn/issues/7526 for more
details.

## _ZFILE_PREFIX {lead}
Magic numbers of supported compression file formats.        '

## _ZFILE_PREFIX {trail}
used with pickle files created before 0.9.3.

## _COMPRESSORS {lead}
Supported compressors

## _MAX_PREFIX_LEN {lead}
The max magic number length of supported compression file types.

## _IO_BUFFER_SIZE {lead}
Buffer size used in io.BufferedReader and io.BufferedWriter

## _is_raw_file {doc}
Check if fileobj is a raw file object, e.g created with open.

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
    

## _detect_compressor#if:hasattr(fileobj, 'peek') {lead}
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

## _read_fileobject#if:compressor == 'compat'/else/if:compressor == 'zlib' {lead}
based on the compressor detected in the file, we open the
correct decompressor file object, wrapped in a buffer.

## _read_fileobject#if:compressor == 'compat'/else/if:compressor == 'zlib'/elif:compressor == 'bz2' and bz2 is not None/if:PY3_OR_LATER/else/assign:fileobj {lead}
In python 2, BZ2File doesn't support a fileobj opened in
binary mode. In this case, we pass the filename.

## _read_fileobject#if:compressor == 'compat'/else/if:compressor == 'zlib'/elif:compressor == 'lzma' or compressor == 'xz'/if:PY3_OR_LATER and lzma is not None/assign:fileobj {lead}
We support lzma only in python 3 because in python 2 users
may have installed the pyliblzma package, which also provides
the lzma module, but that unfortunately doesn't fully support
the buffer interface required by joblib.
See https://github.com/joblib/joblib/issues/403 for details.

## _read_fileobject#if:compressor == 'compat'/else/if:mmap_mode is not None {lead}
Checking if incompatible load parameters with the type of file:
mmap_mode cannot be used with compressed file or in memory buffers
such as io.BytesIO.

## _write_fileobject {doc}
Return the right compressor file object in write mode.

## _MODE_CLOSED {lead}
\##############################################################################
 Joblib zlib compression file object definition

## BinaryZlibFile {doc}
A file object providing transparent zlib (de)compression.

    A BinaryZlibFile can act as a wrapper for an existing file object, or refer
    directly to a named file on disk.

    Note that BinaryZlibFile provides only a *binary* file interface: data read
    is returned as bytes, and data to be written should be given as bytes.

    This object is an adaptation of the BZ2File object and is compatible with
    versions of python >= 2.7.

    If filename is a str or bytes object, it gives the name
    of the file to be opened. Otherwise, it should be a file object,
    which will be used to read or write the compressed data.

    mode can be 'rb' for reading (default) or 'wb' for (over)writing

    If mode is 'wb', compresslevel can be a number between 1
    and 9 specifying the level of compression: 1 produces the least
    compression, and 9 (default) produces the most compression.
    

## BinaryZlibFile._lock {lead}
This lock must be recursive, so that BufferedIOBase's
readline(), readlines() and writelines() don't deadlock.

## BinaryZlibFile.close {doc}
Flush and close the file.

        May be called more than once without error. Once the file is
        closed, any other operation on it will raise a ValueError.
        

## BinaryZlibFile.closed {doc}
True if this file is closed.

## BinaryZlibFile.fileno {doc}
Return the file descriptor for the underlying file.

## BinaryZlibFile.seekable {doc}
Return whether the file supports seeking.

## BinaryZlibFile.readable {doc}
Return whether the file was opened for reading.

## BinaryZlibFile.writable {doc}
Return whether the file was opened for writing.

## BinaryZlibFile._check_not_closed {lead}
Mode-checking helper functions.

## BinaryZlibFile._fill_buffer {lead}
Fill the readahead buffer if it is empty. Returns False on EOF.

## BinaryZlibFile._fill_buffer#while:self._buffer_offset == len(self._buffer) {lead}
Depending on the input data, our call to the decompressor may not
return any data. In this case, try again after reading another block.

## BinaryZlibFile._fill_buffer#while:self._buffer_offset == len(self._buffer)/try/except:EOFError/assign:self._mode {lead}
End-of-stream marker and end of file. We're good.

## BinaryZlibFile._read_all {lead}
Read data until EOF.
If return_data is false, consume the data without returning it.

## BinaryZlibFile._read_all#assign:self._buffer {lead}
The loop assumes that _buffer_offset is 0. Ensure that this is true.

## BinaryZlibFile._read_block {lead}
Read a block of up to n bytes.
If return_data is false, consume the data without returning it.

## BinaryZlibFile._read_block#assign:end {lead}
If we have enough data buffered, return immediately.

## BinaryZlibFile._read_block#assign:self._buffer {lead}
The loop assumes that _buffer_offset is 0. Ensure that this is true.

## BinaryZlibFile.read {doc}
Read up to size uncompressed bytes from the file.

        If size is negative or omitted, read until EOF is reached.
        Returns b'' if the file is already at EOF.
        

## BinaryZlibFile.readinto {doc}
Read up to len(b) bytes into b.

        Returns the number of bytes read (0 for EOF).
        

## BinaryZlibFile.write {doc}
Write a byte string to the file.

        Returns the number of uncompressed bytes written, which is
        always len(data). Note that due to buffering, the file on disk
        may not reflect the data written until close() is called.
        

## BinaryZlibFile.write#with:self._lock/if:isinstance(data, memoryview) {lead}
Convert data type if called by io.BufferedWriter.

## BinaryZlibFile._rewind {lead}
Rewind the file to the beginning of the data stream.

## BinaryZlibFile.seek {doc}
Change the file position.

        The new position is specified by offset, relative to the
        position indicated by whence. Values for whence are:

            0: start of stream (default); offset must not be negative
            1: current stream position
            2: end of stream; offset must not be positive

        Returns the new file position.

        Note that seeking is emulated, so depending on the parameters,
        this operation may be extremely slow.
        

## BinaryZlibFile.seek#with:self._lock/if:whence == 0 {lead}
Recalculate offset as an absolute file position.

## BinaryZlibFile.seek#with:self._lock/if:whence == 0/elif:whence == 2/if:self._size < 0 {lead}
Seeking relative to EOF - we need to know the file's size.

## BinaryZlibFile.seek#with:self._lock/if:offset < self._pos {lead}
Make it so that offset is the number of bytes to skip forward.

## BinaryZlibFile.seek#with:self._lock/call:self._read_block {lead}
Read and discard data until we reach the desired position.

## BinaryZlibFile.tell {doc}
Return the current file position.

## BinaryGzipFile {doc}
A file object providing transparent gzip (de)compression.

    If filename is a str or bytes object, it gives the name
    of the file to be opened. Otherwise, it should be a file object,
    which will be used to read or write the compressed data.

    mode can be 'rb' for reading (default) or 'wb' for (over)writing

    If mode is 'wb', compresslevel can be a number between 1
    and 9 specifying the level of compression: 1 produces the least
    compression, and 9 (default) produces the most compression.
    

## BinaryGzipFile.wbits {trail}
zlib compressor/decompressor wbits value for gzip format.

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
