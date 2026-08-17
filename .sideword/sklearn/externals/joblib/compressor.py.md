---
style: numpy
---

## <module> {doc}
Classes and functions for managing compressors.

## _COMPRESSORS {lead}
Registered compressors

## _ZFILE_PREFIX {lead}
Magic numbers of supported compression file formats.

## _ZFILE_PREFIX {trail}
used with pickle files created before 0.9.3.

## register_compressor {doc}
Register a new compressor.

    Parameters
    -----------
    compressor_name: str.
        The name of the compressor.
    compressor: CompressorWrapper
        An instance of a 'CompressorWrapper'.
    

## CompressorWrapper {doc}
A wrapper around a compressor file object.

    Attributes
    ----------
    obj: a file-like object
        The object must implement the buffer interface and will be used
        internally to compress/decompress the data.
    prefix: bytestring
        A bytestring corresponding to the magic number that identifies the
        file format associated to the compressor.
    extention: str
        The file extension used to automatically select this compressor during
        a dump to a file.
    

## CompressorWrapper.compressor_file {doc}
Returns an instance of a compressor file object.

## CompressorWrapper.decompressor_file {doc}
Returns an instance of a decompressor file object.

## BZ2CompressorWrapper.compressor_file {doc}
Returns an instance of a compressor file object.

## BZ2CompressorWrapper.decompressor_file {doc}
Returns an instance of a decompressor file object.

## BZ2CompressorWrapper.decompressor_file#if:PY3_OR_LATER/else/assign:fileobj {lead}
In python 2, BZ2File doesn't support a fileobj opened in
binary mode. In this case, we pass the filename.

## LZMACompressorWrapper.compressor_file {doc}
Returns an instance of a compressor file object.

## LZMACompressorWrapper.decompressor_file {doc}
Returns an instance of a decompressor file object.

## LZMACompressorWrapper.decompressor_file#if:PY3_OR_LATER and lzma is not None/return {lead}
We support lzma only in python 3 because in python 2 users
may have installed the pyliblzma package, which also provides
the lzma module, but that unfortunately doesn't fully support
the buffer interface required by joblib.
See https://github.com/joblib/joblib/issues/403 for details.

## XZCompressorWrapper.compressor_file {doc}
Returns an instance of a compressor file object.

## LZ4CompressorWrapper.compressor_file {doc}
Returns an instance of a compressor file object.

## LZ4CompressorWrapper.decompressor_file {doc}
Returns an instance of a decompressor file object.

## _MODE_CLOSED {lead}
\##############################################################################
 base file compression/decompression object definition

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
    compression, and 9 produces the most compression. 3 is the default.
    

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
    compression, and 9 produces the most compression. 3 is the default.
    

## BinaryGzipFile.wbits {trail}
zlib compressor/decompressor wbits value for gzip format.
