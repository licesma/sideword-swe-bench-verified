---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see PYFITS.rst

## IO_FITS_MODES {lead}
Maps astropy.io.fits-specific file mode names to the appropriate file
modes to use for the underlying raw files

## FILE_MODES {lead}
Maps OS-level file modes to the appropriate astropy.io.fits specific mode
to use when given file objects but no mode specified; obviously in
IO_FITS_MODES there are overlaps; for example 'readonly' and 'denywrite'
both require the file to be opened in 'rb' mode.  But 'readonly' is the
default behavior for such files if not otherwise specified.
Note: 'ab' is only supported for 'ostream' which is output-only.

## TEXT_RE {lead}
A match indicates the file was opened in text mode, which is not allowed

## MEMMAP_MODES {lead}
readonly actually uses copyonwrite for mmap so that readonly without mmap and
with mmap still have to same behavior with regard to updating the array.  To
get a truly readonly mmap use denywrite
the name 'denywrite' comes from a deprecated flag to mmap() on Linux--it
should be clarified that 'denywrite' mode is not directly analogous to the
use of that flag; it was just taken, for lack of anything better, as a name
that means something like "read only" but isn't readonly.

## GZIP_MAGIC {lead}
TODO: Eventually raise a warning, and maybe even later disable the use of
'copyonwrite' and 'denywrite' modes unless memmap=True.  For now, however,
that would generate too many warnings for too many users.  If nothing else,
wait until the new logging system is in place.

## _File {doc}

    Represents a FITS file on disk (or in some other file-like object).
    

## _File.__init__#if:fileobj is None/else/if:isinstance(fileobj, pathlib.Path) {lead}
If fileobj is of type pathlib.Path

## _File.__init__#if:fileobj is None/else/if:isinstance(fileobj, pathlib.Path)/elif:isinstance(fileobj, bytes)/raise:TypeError {lead}
Using bytes as filename is tricky, it's deprecated for Windows
in Python 3.5 (because it could lead to false-positives) but
was fixed and un-deprecated in Python 3.6.
However it requires that the bytes object is encoded with the
file system encoding.
Probably better to error out and ask for a str object instead.
TODO: This could be revised when Python 3.5 support is dropped
See also: https://github.com/astropy/astropy/issues/6789

## _File._mmap {lead}
Holds mmap instance for files that use mmap

## _File.__init__#if:isinstance(fileobj, str) and mode not in ('ostream', 'append', 'update') and _is_url(fileobj) {lead}
Handle raw URLs

## _File.__init__#if:isinstance(fileobj, str) and mode not in ('ostream', 'append', 'update') and _is_url(fileobj)/elif:isinstance(fileobj, http.client.HTTPResponse) {lead}
Handle responses from URL requests that have already been opened

## _File.file_like {lead}
Underlying fileobj is a file-like object, but an actual file object

## _File.__init__#assign:self.close_on_error {lead}
Should the object be closed on error: see
https://github.com/astropy/astropy/issues/6168

## _File.__init__#assign:self.compression {lead}
More defaults to be adjusted below as necessary

## _File.__init__#if:isfile(fileobj)~2 {lead}
Initialize the internal self._file object

## _File.__init__#if:isinstance(fileobj, gzip.GzipFile)/elif:isinstance(fileobj, zipfile.ZipFile)/assign:self.compression {lead}
Reading from zip files is supported but not writing (yet)

## _File.__init__#if:mode == 'ostream' or self.compression or not hasattr(self._file, 'seek') {lead}
For 'ab+' mode, the pointer is at the end after the open in
Linux, but is at the beginning in Solaris.

## _File.size {lead}
For output stream start with a truncated file.
For compressed files we can't really guess at the size

## _File.__init__#if:self.memmap/if:not isfile(self._file)/elif:not self.readonly and not self._mmap_available/assign:self.memmap {lead}
Test mmap.flush--see
https://github.com/astropy/astropy/issues/968

## _File.__enter__ {lead}
Support the 'with' statement

## _File.read#try/except:OSError/if:self.compression == 'gzip' {lead}
On some versions of Python, it appears, GzipFile will raise an
OSError if you try to read past its end (as opposed to just
returning '')

## _File.readarray {doc}

        Similar to file.read(), but returns the contents of the underlying
        file as a numpy array (or mmap'd array if memmap=True) rather than a
        string.

        Usually it's best not to use the `size` argument with this method, but
        it's provided for compatibility.
        

## _File.readarray#try/if:self.memmap/if:self._mmap is None/assign:memmap {lead}
Instantiate Memmap array of the file offset at 0 (so we
can return slices of it to offset anywhere else into the
file)

## _File.readarray#try/if:self.memmap/if:self._mmap is None/assign:self._mmap {lead}
Now we immediately discard the memmap array; we are
really just using it as a factory function to instantiate
the mmap object in a convenient way (may later do away
with this usage)

## _File.readarray#try/if:self.memmap/if:self._mmap is None/assign:memmap._mmap {lead}
Prevent dorking with self._memmap._mmap by memmap.__del__
in Numpy 1.6 (see
https://github.com/numpy/numpy/commit/dcc355a0b179387eeba10c95baf2e1eb21d417c7)

## _File.readarray#try/finally/call:self._file.seek {lead}
Make sure we leave the file in the position we found it; on
some platforms (e.g. Windows) mmaping a file handle can also
reset its file pointer

## _File.writearray {doc}

        Similar to file.write(), but writes a numpy array instead of a string.

        Also like file.write(), a flush() or close() may be needed before
        the file on disk reflects the data written.
        

## _File.close {doc}

        Close the 'physical' FITS file.
        

## _File.close#assign:self._mmap {lead}
Set self._memmap to None anyways since no new .data attributes can be
loaded after the file is closed

## _File._maybe_close_mmap {doc}

        When mmap is in use these objects hold a reference to the mmap of the
        file (so there is only one, shared by all HDUs that reference this
        file).

        This will close the mmap if there are no arrays referencing it.
        

## _File._overwrite_existing {doc}
Overwrite an existing file if ``overwrite`` is ``True``, otherwise
        raise an OSError.  The exact behavior of this method depends on the
        _File object state and is only meant for use within the ``_open_*``
        internal methods.
        

## _File._overwrite_existing#if:(self.file_like and hasattr(fileobj, 'len') and fileobj.len > 0) or (os.path.exists(self.name) and os.path.getsize(self.name) != 0) {lead}
The file will be overwritten...

## _File._try_read_compressed {doc}
Attempt to determine if the given file is compressed

## _File._try_read_compressed#if:ext == '.gz' or magic.startswith(GZIP_MAGIC)/assign:kwargs {lead}
Handle gzip files

## _File._try_read_compressed#if:ext == '.gz' or magic.startswith(GZIP_MAGIC)/elif:ext == '.zip' or magic.startswith(PKZIP_MAGIC)/call:self._open_zipfile {lead}
Handle zip files

## _File._try_read_compressed#if:ext == '.gz' or magic.startswith(GZIP_MAGIC)/elif:ext == '.bz2' or magic.startswith(BZIP2_MAGIC)/if:mode in ['update', 'append'] {lead}
Handle bzip2 files

## _File._try_read_compressed#if:ext == '.gz' or magic.startswith(GZIP_MAGIC)/elif:ext == '.bz2' or magic.startswith(BZIP2_MAGIC)/assign:bzip2_mode {lead}
bzip2 only supports 'w' and 'r' modes

## _File._open_fileobj {doc}
Open a FITS file from a file object (including compressed files).

## _File._open_fileobj#try {lead}
Attempt to determine if the file represented by the open file object
is compressed

## _File._open_fileobj#try/if:mode in ['ostream', 'append'] {lead}
We need to account for the possibility that the underlying file
handle may have been opened with either 'ab' or 'ab+', which
means that the current file position is at the end of the file.

## _File._open_fileobj#try/call:self._file.seek {lead}
No matter whether the underlying file was opened with 'ab' or
'ab+', we need to return to the beginning of the file in order
to properly process the FITS header (and handle the possibility
of a compressed file).

## _File._open_filelike {doc}
Open a FITS file from a file-like object, i.e. one that has
        read and/or write methods.
        

## _File._open_filelike#if:isinstance(fileobj, zipfile.ZipFile)/return {lead}
We can bypass any additional checks at this point since now
self._file points to the temp file extracted from the zip

## _File._open_filelike#if:not hasattr(self._file, 'seek') or not hasattr(self._file, 'tell') {lead}
If there is not seek or tell methods then set the mode to
output streaming.

## _File._open_filelike#if:self.mode in ('update', 'append', 'ostream') and not hasattr(self._file, 'write') {lead}
Any "writeable" mode requires a write() method on the file object

## _File._open_filelike#if:self.mode != 'ostream' and not hasattr(self._file, 'read') {lead}
Any mode except for 'ostream' requires readability

## _File._open_filename {doc}
Open a FITS file from a filename string.

## _File._open_filename#if:not (isinstance(self._file, bz2.BZ2File) and mode == 'ostream') {lead}
Make certain we're back at the beginning of the file
BZ2File does not support seek when the file is open for writing, but
when opening a file for write, bz2.BZ2File always truncates anyway.

## _File._mmap_available {doc}
Tests that mmap, and specifically mmap.flush works.  This may
        be the case on some uncommon platforms (see
        https://github.com/astropy/astropy/issues/968).

        If mmap.flush is found not to work, ``self.memmap = False`` is
        set and a warning is issued.
        

## _File._mmap_available#try/call:os.write {lead}
Windows does not allow mappings on empty files

## _File._open_zipfile {doc}
Limited support for zipfile.ZipFile objects containing a single
        a file.  Allows reading only for now by extracting the file to a
        tempfile.
        

## _File._open_zipfile#call:self._file.seek {lead}
We just wrote the contents of the first file in the archive to a new
temp file, which now serves as our underlying file object. So it's
necessary to reset the position back to the beginning
