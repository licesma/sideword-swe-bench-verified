---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
 This module contains helper functions for accessing, downloading, and
caching data files.


## Conf {doc}

    Configuration parameters for `astropy.utils.data`.
    

## Conf.compute_hash_block_size#arg:2 ** 16 {trail}
64K

## Conf.download_block_size#arg:2 ** 16 {trail}
64K

## CacheMissingWarning {doc}

    This warning indicates the standard cache directory is not accessible, with
    the first argument providing the warning message. If args[1] is present, it
    is a filename indicating the path to a temporary file that was created to
    store a remote data download in the absence of the cache.
    

## _is_url {doc}

    Test whether a string is a valid URL

    Parameters
    ----------
    string : str
        The string to test
    

## _is_url#return {lead}
we can't just check that url.scheme is not an empty string, because
file paths in windows would return a non-empty scheme (e.g. e:\\
returns 'e').

## _is_inside#return {lead}
We have to try realpath too to avoid issues with symlinks, but we leave
abspath because some systems like debian have the absolute path (with no
symlinks followed) match, but the real directories in different
locations, so need to try both cases.

## get_readable_fileobj {doc}

    Given a filename, pathlib.Path object or a readable file-like object, return a context
    manager that yields a readable file-like object.

    This supports passing filenames, URLs, and readable file-like objects,
    any of which can be compressed in gzip, bzip2 or lzma (xz) if the
    appropriate compression libraries are provided by the Python installation.

    Notes
    -----

    This function is a context manager, and should be used for example
    as::

        with get_readable_fileobj('file.dat') as f:
            contents = f.read()

    Parameters
    ----------
    name_or_obj : str or file-like object
        The filename of the file to access (if given as a string), or
        the file-like object to access.

        If a file-like object, it must be opened in binary mode.

    encoding : str, optional
        When `None` (default), returns a file-like object with a
        ``read`` method that returns `str` (``unicode``) objects, using
        `locale.getpreferredencoding` as an encoding.  This matches
        the default behavior of the built-in `open` when no ``mode``
        argument is provided.

        When ``'binary'``, returns a file-like object where its ``read``
        method returns `bytes` objects.

        When another string, it is the name of an encoding, and the
        file-like object's ``read`` method will return `str` (``unicode``)
        objects, decoded from binary using the given encoding.

    cache : bool, optional
        Whether to cache the contents of remote URLs.

    show_progress : bool, optional
        Whether to display a progress bar if the file is downloaded
        from a remote server.  Default is `True`.

    remote_timeout : float
        Timeout for remote requests in seconds (default is the configurable
        `astropy.utils.data.Conf.remote_timeout`, which is 3s by default)

    Returns
    -------
    file : readable file-like object
    

## get_readable_fileobj#assign:PATH_TYPES {lead}
close_fds is a list of file handles created by this function
that need to be closed.  We don't want to always just close the
returned file handle, because it may simply be the file handle
passed in.  In that case it is not the responsibility of this
function to close it: doing so could result in a "double close"
and an "invalid file descriptor" exception.

## get_readable_fileobj#if:remote_timeout is None/assign:remote_timeout {lead}
use configfile default

## get_readable_fileobj#if:isinstance(name_or_obj, PATH_TYPES) {lead}
Get a file object to the content

## get_readable_fileobj#if:isinstance(name_or_obj, PATH_TYPES)/assign:name_or_obj {lead}
name_or_obj could be a Path object if pathlib is available

## get_readable_fileobj#if:not hasattr(fileobj, 'seek') {lead}
Check if the file object supports random access, and if not,
then wrap it in a BytesIO buffer.  It would be nicer to use a
BufferedReader to avoid reading loading the whole file first,
but that is not compatible with streams or urllib2.urlopen
objects on Python 2.x.

## get_readable_fileobj#assign:signature {lead}
Now read enough bytes to look at signature

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08' {trail}
gzip

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/try/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really gzip

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/try/except:(OSError, EOFError, struct.error) {trail}
invalid gzip file

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'BZh' {trail}
bzip2

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'BZh'/try~2/with:NamedTemporaryFile("wb", delete=False) {lead}
bz2.BZ2File does not support file objects, only filenames, so we
need to write the data to a temporary file

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'BZh'/try~2/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really bzip2

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'BZh'/try~2/except:OSError {trail}
invalid bzip2 file

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'BZh'/try~2/except:OSError/call:fileobj_new.close {post}
raise

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'\xfd7z' {trail}
xz

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'\xfd7z'/try/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really xz

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'\xfd7z'/try/except:(OSError, EOFError) {trail}
invalid xz file

## get_readable_fileobj#if:signature[:3] == b'\x1f\x8b\x08'/elif:signature[:3] == b'\xfd7z'/try/except:(OSError, EOFError)/call:fileobj_new.close {post}
should we propagate this to the caller to signal bad content?
raise ValueError(e)

## get_readable_fileobj#assign:needs_textio_wrapper {lead}
By this point, we have a file, io.FileIO, gzip.GzipFile, bz2.BZ2File
or lzma.LZMAFile instance opened in binary mode (that is, read
returns bytes).  Now we need to, if requested, wrap it in a
io.TextIOWrapper so read will return unicode based on the
encoding parameter.

## get_readable_fileobj#if:needs_textio_wrapper/try {lead}
A bz2.BZ2File can not be wrapped by a TextIOWrapper,
so we decompress it to a temporary file and then
return a handle to that.

## get_readable_fileobj#if:needs_textio_wrapper/call:fileobj.seek {lead}
Ensure that file is at the start - io.FileIO will for
example not always be at the start:
>>> import io
>>> f = open('test.fits', 'rb')
>>> f.read(4)
'SIMP'
>>> f.seek(0)
>>> fileobj = io.FileIO(f.fileno())
>>> fileobj.tell()
4096L

## get_file_contents {doc}

    Retrieves the contents of a filename or file-like object.

    See  the `get_readable_fileobj` docstring for details on parameters.

    Returns
    -------
    content
        The content of the file (as requested by ``encoding``).

    

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/elif:os.path.isfile(datafn) {trail}
local file

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/else {trail}
remote file

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/else/for:url in all_urls/try/with:get_readable_fileobj(url + data_name, encoding=encoding, cache=cache)/call:fileobj.read {lead}
We read a byte to trigger any URLErrors

## get_pkg_data_filename#if:remote_timeout is None/assign:remote_timeout {lead}
use configfile default

## get_pkg_data_filename#if:data_name.startswith('hash/')/assign:hashfn {lead}
first try looking for a local version if a hash is specified

## get_pkg_data_filename#if:data_name.startswith('hash/')/else/if:os.path.isdir(datafn)/elif:os.path.isfile(datafn) {trail}
local file

## get_pkg_data_filename#if:data_name.startswith('hash/')/else/if:os.path.isdir(datafn)/else {trail}
remote file

## get_pkg_data_contents {doc}

    Retrieves a data file from the standard locations and returns its
    contents as a bytes object.

    Parameters
    ----------
    data_name : str
        Name/location of the desired data file.  One of the following:

            * The name of a data file included in the source
              distribution.  The path is relative to the module
              calling this function.  For example, if calling from
              ``astropy.pkname``, use ``'data/file.dat'`` to get the
              file in ``astropy/pkgname/data/file.dat``.  Double-dots
              can be used to go up a level.  In the same example, use
              ``'../data/file.dat'`` to get ``astropy/data/file.dat``.
            * If a matching local file does not exist, the Astropy
              data server will be queried for the file.
            * A hash like that produced by `compute_hash` can be
              requested, prefixed by 'hash/'
              e.g. 'hash/34c33b3eb0d56eb9462003af249eff28'.  The hash
              will first be searched for locally, and if not found,
              the Astropy data server will be queried.
            * A URL to some other file.

    package : str, optional
        If specified, look for a file relative to the given package, rather
        than the default of looking relative to the calling module's package.


    encoding : str, optional
        When `None` (default), returns a file-like object with a
        ``read`` method that returns `str` (``unicode``) objects, using
        `locale.getpreferredencoding` as an encoding.  This matches
        the default behavior of the built-in `open` when no ``mode``
        argument is provided.

        When ``'binary'``, returns a file-like object where its ``read``
        method returns `bytes` objects.

        When another string, it is the name of an encoding, and the
        file-like object's ``read`` method will return `str` (``unicode``)
        objects, decoded from binary using the given encoding.

    cache : bool
        If True, the file will be downloaded and saved locally or the
        already-cached local copy will be accessed. If False, the
        file-like object will directly access the resource (e.g. if a
        remote URL is accessed, an object like that from
        `urllib.request.urlopen` is returned).

    Returns
    -------
    contents : bytes
        The complete contents of the file as a bytes object.

    Raises
    ------
    urllib2.URLError, urllib.error.URLError
        If a remote file cannot be found.
    OSError
        If problems occur writing or reading a local file.

    See Also
    --------
    get_pkg_data_fileobj : returns a file-like object with the data
    get_pkg_data_filename : returns a local name for a file containing the data
    

## compute_hash {doc}
 Computes the MD5 hash for a file.

    The hash for a data file is used for looking up data files in a unique
    fashion. This is of particular use for tests; a test may require a
    particular version of a particular file, in which case it can be accessed
    via hash to get the appropriate version.

    Typically, if you wish to write a test that requires a particular data
    file, you will want to submit that file to the astropy data servers, and
    use
    e.g. ``get_pkg_data_filename('hash/34c33b3eb0d56eb9462003af249eff28')``,
    but with the hash for your file in place of the hash in the example.

    Parameters
    ----------
    localfn : str
        The path to the file for which the hash should be generated.

    Returns
    -------
    md5hash : str
        The hex digest of the MD5 hash for the contents of the ``localfn``
        file.

    

## _find_pkg_data_path {doc}

    Look for data in the source-included data directories and return the
    path.
    

## _find_pkg_data_path#if:package is None/if:module is None/return {lead}
not called from inside an astropy package.  So just pass name
through

## _find_pkg_data_path#if:package is None/if:not hasattr(module, '__package__') or not module.__package__/if:'.' in module.__name__ {lead}
The __package__ attribute may be missing or set to None; see
PEP-366, also astropy issue #1256

## _find_hash_fn {doc}

    Looks for a local file by hash - returns file name if found and a valid
    file, otherwise returns None.
    

## get_free_space_in_dir {doc}

    Given a path to a directory, returns the amount of free space (in
    bytes) on that filesystem.

    Parameters
    ----------
    path : str
        The path to a directory

    Returns
    -------
    bytes : int
        The amount of free space on the partition that the directory
        is on.
    

## check_free_space_in_dir {doc}

    Determines if a given directory has enough space to hold a file of
    a given size.  Raises an OSError if the file would be too large.

    Parameters
    ----------
    path : str
        The path to a directory

    size : int
        A proposed filesize (in bytes)

    Raises
    -------
    OSError : There is not enough room on the filesystem
    

## download_file {doc}

    Accepts a URL, downloads and optionally caches the result
    returning the filename, with a name determined by the file's MD5
    hash. If ``cache=True`` and the file is present in the cache, just
    returns the filename.

    Parameters
    ----------
    remote_url : str
        The URL of the file to download

    cache : bool, optional
        Whether to use the cache

    show_progress : bool, optional
        Whether to display a progress bar during the download (default
        is `True`)

    timeout : float, optional
        The timeout, in seconds.  Otherwise, use
        `astropy.utils.data.Conf.remote_timeout`.

    Returns
    -------
    local_path : str
        Returns the local path that the file was download to.

    Raises
    ------
    urllib2.URLError, urllib.error.URLError
        Whenever there's a problem getting the remote file.
    

## download_file#if:cache/try/except:OSError/assign:missing_cache {trail}
indicates that the cache is missing to raise a warning later

## download_file#if:url_key.startswith(conf.dataurl) and conf.dataurl not in _dataurls_to_alias {lead}
Check if URL is Astropy data server, which has alias, and cache it.

## download_file#try/if:cache~1/with:shelve.open(urlmapfn) {lead}
We don't need to acquire the lock here, since we are only reading

## download_file#try/if:cache~1/with:shelve.open(urlmapfn)/if:url_key in url2hash/else {lead}
If there is a cached copy from mirror, use it.

## download_file#try/with:urllib.request.urlopen(remote_url, timeout=timeout)/assign:hash {lead}
keep a hash to rename the local file to the hashed name

## download_file#try/if:cache~2/try/with:shelve.open(urlmapfn)/if:url_key in url2hash {lead}
We check now to see if another process has
inadvertently written the file underneath us
already

## download_file#try/except:socket.timeout/raise:urllib.error.URLError {lead}
this isn't supposed to happen, but occasionally a socket.timeout gets
through.  It's supposed to be caught in `urrlib2` and raised in this
way, but for some reason in mysterious circumstances it doesn't. So
we'll just re-raise it here instead

## is_url_in_cache {doc}

    Check if a download from ``url_key`` is in the cache.

    Parameters
    ----------
    url_key : string
        The URL retrieved

    Returns
    -------
    in_cache : bool
        `True` if a download from ``url_key`` is in the cache
    

## is_url_in_cache#try {lead}
The code below is modified from astropy.utils.data.download_file()

## download_files_in_parallel {doc}

    Downloads multiple files in parallel from the given URLs.  Blocks until
    all files have downloaded.  The result is a list of local file paths
    corresponding to the given urls.

    Parameters
    ----------
    urls : list of str
        The URLs to retrieve.

    cache : bool, optional
        Whether to use the cache (default is `True`).

        .. versionchanged:: 3.0
            The default was changed to ``True`` and setting it to ``False`` will
            print a Warning and set it to ``True`` again, because the function
            will not work properly without cache.

    show_progress : bool, optional
        Whether to display a progress bar during the download (default
        is `True`)

    timeout : float, optional
        Timeout for each individual requests in seconds (default is the
        configurable `astropy.utils.data.Conf.remote_timeout`).

    Returns
    -------
    paths : list of str
        The local file paths corresponding to the downloaded URLs.
    

## download_files_in_parallel#if:not cache/call:warn {lead}
See issue #6662, on windows won't work because the files are removed
again before they can be used. On *NIX systems it will behave as if
cache was set to True because multiprocessing cannot insert the items
in the list of to-be-removed files.

## download_files_in_parallel#assign:combined_urls {lead}
Combine duplicate URLs

## _tempfilestodel {lead}
This is used by download_file and _deltemps to determine the files to delete
when the interpreter exits

## clear_download_cache {doc}
 Clears the data file cache by deleting the local file(s).

    Parameters
    ----------
    hashorurl : str or None
        If None, the whole cache is cleared.  Otherwise, either specifies a
        hash for the cached file that is supposed to be deleted, or a URL that
        should be removed from the cache if present.
    

## clear_download_cache#try~2/if:hashorurl is None/if:os.path.exists(dldir) {lead}
dldir includes both the download files and the urlmapfn.  This structure
is required since we cannot know a priori the actual file name corresponding
to the shelve map named urlmapfn.

## clear_download_cache#try~2/if:hashorurl is None/else/with:shelve.open(urlmapfn)/if:os.path.exists(filepath)/elif:hash_key in url2hash/if:os.path.exists(filepath)/call:os.unlink {lead}
Make sure the filepath still actually exists (perhaps user removed it)

## clear_download_cache#try~2/if:hashorurl is None/else/with:shelve.open(urlmapfn)/if:os.path.exists(filepath)/elif:hash_key in url2hash {post}
Otherwise could not find file or url, but no worries.
Clearing download cache just makes sure that the file or url
is no longer in the cache regardless of starting condition.

## clear_download_cache#try~2/finally/if:os.path.exists(os.path.join(dldir, 'lock')) {lead}
the lock will be gone if rmtree was used above, but release otherwise

## _get_download_cache_locs {doc}
 Finds the path to the data cache directory and makes them if
    they don't exist.

    Returns
    -------
    datadir : str
        The path to the data cache directory.
    shelveloc : str
        The path to the shelve object that stores the cache info.
    

## _get_download_cache_locs#assign:py_version {lead}
datadir includes both the download files and the shelveloc.  This structure
is required since we cannot know a priori the actual file name corresponding
to the shelve map named shelveloc.  (The backend can vary and is allowed to
do whatever it wants with the filename.  Filename munging can and does happen
in practice).

## _acquire_download_cache_lock {lead}
the cache directory must be locked before any writes are performed.  Same for
the hash shelve, so this should be used for both.

## _acquire_download_cache_lock {doc}

    Uses the lock directory method.  This is good because `mkdir` is
    atomic at the system call level, so it's thread-safe.
    

## _acquire_download_cache_lock#for:i in range(conf.download_cache_lock_attempts)/try/with:open(os.path.join(lockdir, 'pid'), 'w') {lead}
write the pid of this process for informational purposes

## _release_download_cache_lock#if:os.path.isdir(lockdir)/assign:pidfn {lead}
if the pid file is present, be sure to remove it

## get_cached_urls {doc}

    Get the list of URLs in the cache. Especially useful for looking up what
    files are stored in your cache when you don't have internet access.

    Returns
    -------
    cached_urls : list
        List of cached URLs.
    

## get_cached_urls#try {lead}
The code below is modified from astropy.utils.data.download_file()
