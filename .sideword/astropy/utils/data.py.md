---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Functions for accessing, downloading, and caching data files.

## <module>#import:sys {lead}
import ssl moved inside functions using ssl to avoid import failure
when running in pyodide/Emscripten

## certifi {lead}
certifi support is optional; when available it will be used for TLS/SSL
downloads

## __all__ {lead}
Order here determines order in the autosummary

## _NonClosingBufferedReader.__del__#try/call:self.detach {lead}
NOTE: self.raw will not be closed, but left in the state
it was in at detactment

## _NonClosingTextIOWrapper.__del__#try/call:self.detach {lead}
NOTE: self.stream will not be closed, but left in the state
it was in at detactment

## Conf {doc}

    Configuration parameters for `astropy.utils.data`.
    

## Conf.compute_hash_block_size#arg:2**16 {trail}
64K

## Conf.download_block_size#arg:2**16 {trail}
64K

## CacheMissingWarning {doc}

    This warning indicates the standard cache directory is not accessible, with
    the first argument providing the warning message. If args[1] is present, it
    is a filename indicating the path to a temporary file that was created to
    store a remote data download in the absence of the cache.
    

## is_url {doc}

    Test whether a string is a valid URL for :func:`download_file`.

    Parameters
    ----------
    string : str
        The string to test.

    Returns
    -------
    status : bool
        String is URL or not.

    

## is_url#return {lead}
we can't just check that url.scheme is not an empty string, because
file paths in windows would return a non-empty scheme (e.g. e:\\
returns 'e').

## _is_url {lead}
Backward compatibility because some downstream packages allegedly uses it.

## _requires_fsspec {doc}
Does the `url` require the optional ``fsspec`` dependency to open?

## _is_inside#return {lead}
We have to try realpath too to avoid issues with symlinks, but we leave
abspath because some systems like debian have the absolute path (with no
symlinks followed) match, but the real directories in different
locations, so need to try both cases.

## get_readable_fileobj {doc}
Yield a readable, seekable file-like object from a file or URL.

    This supports passing filenames, URLs, and readable file-like objects,
    any of which can be compressed in gzip, bzip2 or lzma (xz) if the
    appropriate compression libraries are provided by the Python installation.

    Notes
    -----
    This function is a context manager, and should be used for example
    as::

        with get_readable_fileobj('file.dat') as f:
            contents = f.read()

    If a URL is provided and the cache is in use, the provided URL will be the
    name used in the cache. The contents may already be stored in the cache
    under this URL provided, they may be downloaded from this URL, or they may
    be downloaded from one of the locations listed in ``sources``. See
    `~download_file` for details.

    Parameters
    ----------
    name_or_obj : str or file-like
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

    cache : bool or "update", optional
        Whether to cache the contents of remote URLs. If "update",
        check the remote URL for a new version but store the result
        in the cache.

    show_progress : bool, optional
        Whether to display a progress bar if the file is downloaded
        from a remote server.  Default is `True`.

    remote_timeout : float
        Timeout for remote requests in seconds (default is the configurable
        `astropy.utils.data.Conf.remote_timeout`).

    sources : list of str, optional
        If provided, a list of URLs to try to obtain the file from. The
        result will be stored under the original URL. The original URL
        will *not* be tried unless it is in this list; this is to prevent
        long waits for a primary server that is known to be inaccessible
        at the moment.

    http_headers : dict or None
        HTTP request headers to pass into ``urlopen`` if needed. (These headers
        are ignored if the protocol for the ``name_or_obj``/``sources`` entry
        is not a remote HTTP URL.) In the default case (None), the headers are
        ``User-Agent: some_value`` and ``Accept: */*``, where ``some_value``
        is set by ``astropy.utils.data.conf.default_http_user_agent``.

    use_fsspec : bool, optional
        Use `fsspec.open` to open the file? Defaults to `False` unless
        ``name_or_obj`` starts with the Amazon S3 storage prefix ``s3://``
        or the Google Cloud Storage prefix ``gs://``.  Can also be used for paths
        with other prefixes (e.g. ``http://``) but in this case you must
        explicitly pass ``use_fsspec=True``.
        Use of this feature requires the optional ``fsspec`` package.
        A ``ModuleNotFoundError`` will be raised if the dependency is missing.

        .. versionadded:: 5.2

    fsspec_kwargs : dict, optional
        Keyword arguments passed on to `fsspec.open`. This can be used to
        configure cloud storage credentials and caching behavior.
        For example, pass ``fsspec_kwargs={"anon": True}`` to enable
        anonymous access to Amazon S3 open data buckets.
        See ``fsspec``'s documentation for available parameters.

        .. versionadded:: 5.2

    close_files : bool, optional
        Close the file object when exiting the context manager.
        Default is `True`.

        .. versionadded:: 5.2

    Returns
    -------
    file : readable file-like
    

## get_readable_fileobj#param:close_files {post}
close_fds is a list of file handles created by this function
that need to be closed.  We don't want to always just close the
returned file handle, because it may simply be the file handle
passed in.  In that case it is not the responsibility of this
function to close it: doing so could result in a "double close"
and an "invalid file descriptor" exception.

## get_readable_fileobj#if:remote_timeout is None/assign:remote_timeout {lead}
use configfile default

## get_readable_fileobj#if:use_fsspec is None and _requires_fsspec(name_or_obj) {lead}
Have `use_fsspec` default to ``True`` if the user passed an Amazon S3
or Google Cloud Storage URI.

## get_readable_fileobj#if:isinstance(name_or_obj, os.PathLike) {lead}
name_or_obj could be an os.PathLike object

## get_readable_fileobj#if:isinstance(name_or_obj, str) {lead}
Get a file object to the content

## get_readable_fileobj#if:isinstance(name_or_obj, str)/if:use_fsspec {lead}
Use fsspec to open certain cloud-hosted files (e.g., AWS S3, Google Cloud Storage)

## get_readable_fileobj#if:isinstance(name_or_obj, str)/if:use_fsspec/import:fsspec {trail}
local import because it is a niche dependency

## get_readable_fileobj#if:not hasattr(fileobj, "seek") {lead}
Check if the file object supports random access, and if not,
then wrap it in a BytesIO buffer.  It would be nicer to use a
BufferedReader to avoid reading loading the whole file first,
but that might not be compatible with all possible I/O classes.

## get_readable_fileobj#if:not hasattr(fileobj, "seek")/try/assign:fileobj {lead}
py.path.LocalPath objects have .read() method but it uses
text mode, which won't work. .read_binary() does, and
surely other ducks would return binary contents when
called like this.
py.path.LocalPath is what comes from the legacy tmpdir fixture
in pytest.

## get_readable_fileobj#assign:signature {lead}
Now read enough bytes to look at signature

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08" {trail}
gzip

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/try/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really gzip

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/try/except:(OSError, EOFError, struct.error) {trail}
invalid gzip file

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"BZh" {trail}
bzip2

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"BZh"/try~2/with:NamedTemporaryFile("wb", delete=False) {lead}
bz2.BZ2File does not support file objects, only filenames, so we
need to write the data to a temporary file

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"BZh"/try~2/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really bzip2

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"BZh"/try~2/except:OSError {trail}
invalid bzip2 file

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"BZh"/try~2/except:OSError/call:fileobj_new.close {post}
raise

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"\xfd7z" {trail}
xz

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"\xfd7z"/try/call:fileobj_new.read/arg:1 {trail}
need to check that the file is really xz

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"\xfd7z"/try/except:(OSError, EOFError) {trail}
invalid xz file

## get_readable_fileobj#if:signature[:3] == b"\x1f\x8b\x08"/elif:signature[:3] == b"\xfd7z"/try/except:(OSError, EOFError)/call:fileobj_new.close {post}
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
    object
        The content of the file (as requested by ``encoding``).
    

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/elif:os.path.isfile(datafn) {trail}
local file

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/else {trail}
remote file

## get_pkg_data_fileobj#if:os.path.isdir(datafn)/else/with:get_readable_fileobj( conf.dataurl + data_name, encoding=encoding, cache=cache, sources=[conf.dataurl + data_name, conf.dataurl_mirror + data_name], )/call:fileobj.read {lead}
We read a byte to trigger any URLErrors

## get_pkg_data_filename#if:remote_timeout is None/assign:remote_timeout {lead}
use configfile default

## get_pkg_data_filename#if:data_name.startswith("hash/")/assign:hashfn {lead}
first try looking for a local version if a hash is specified

## get_pkg_data_filename#if:data_name.startswith("hash/")/else/if:os.path.isdir(datafn)/elif:os.path.isfile(datafn) {trail}
local file

## get_pkg_data_filename#if:data_name.startswith("hash/")/else/if:os.path.isdir(datafn)/else {trail}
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
    urllib.error.URLError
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
    hash : str
        The hex digest of the cryptographic hash for the contents of the
        ``localfn`` file.
    

## get_pkg_data_path {doc}
Get path from source-included data directories.

    Parameters
    ----------
    *path : str
        Name/location of the desired data file/directory.
        May be a tuple of strings for ``os.path`` joining.

    package : str or None, optional, keyword-only
        If specified, look for a file relative to the given package, rather
        than the calling module's package.

    Returns
    -------
    path : str
        Name/location of the desired data file/directory.

    Raises
    ------
    ImportError
        Given package or module is not importable.
    RuntimeError
        If the local data file is outside of the package's tree.

    

## get_pkg_data_path#if:package is None/if:module is None/return {lead}
not called from inside an astropy package.  So just pass name
through

## get_pkg_data_path#if:package is None/if:not hasattr(module, "__package__") or not module.__package__/if:"." in module.__name__ {lead}
The __package__ attribute may be missing or set to None; see
PEP-366, also astropy issue #1256

## get_pkg_data_path#if:package is None/else/assign:module {lead}
package errors if it isn't a str
so there is no need for checks in the containing if/else

## get_pkg_data_path#assign:module_path {lead}
module path within package

## get_pkg_data_path#assign:rootpkgname {lead}
Check that file is inside tree.

## _find_hash_fn {doc}

    Looks for a local file by hash - returns file name if found and a valid
    file, otherwise returns None.
    

## get_free_space_in_dir {doc}

    Given a path to a directory, returns the amount of free space
    on that filesystem.

    Parameters
    ----------
    path : str
        The path to a directory.

    unit : bool or `~astropy.units.Unit`
        Return the amount of free space as Quantity in the given unit,
        if provided. Default is `False` for backward-compatibility.

    Returns
    -------
    free_space : int or `~astropy.units.Quantity`
        The amount of free space on the partition that the directory is on.
        If ``unit=False``, it is returned as plain integer (in bytes).

    

## get_free_space_in_dir#if:not os.path.isdir(path)/raise:OSError {post}
Actually you can on Linux but I want to avoid code that fails
on Windows only.

## get_free_space_in_dir#if:unit/if:unit is True {lead}
TODO: Automatically determine best prefix to use.

## check_free_space_in_dir {doc}

    Determines if a given directory has enough space to hold a file of
    a given size.

    Parameters
    ----------
    path : str
        The path to a directory.

    size : int or `~astropy.units.Quantity`
        A proposed filesize. If not a Quantity, assume it is in bytes.

    Raises
    ------
    OSError
        There is not enough room on the filesystem.
    

## _build_urlopener {doc}

    Helper for building a `urllib.request.build_opener` which handles TLS/SSL.
    

## _build_urlopener#import:ssl {lead}
Import ssl here to avoid import failure when running in pyodide/Emscripten

## _try_url_open {doc}
Helper for opening a URL while handling TLS/SSL verification issues.

## _try_url_open#import:ssl {lead}
Import ssl here to avoid import failure when running in pyodide/Emscripten

## _try_url_open#assign:ssl_context {lead}
Always try first with a secure connection
_build_urlopener uses lru_cache, so the ssl_context argument must be
converted to a hashshable type (a set of 2-tuples)

## _try_url_open#try/except:urllib.error.URLError/if:isinstance(reason, ssl.SSLError) and reason.reason == "CERTIFICATE_VERIFY_FAILED"/if:not allow_insecure/else/assign:urlopener {lead}
Try again with a new urlopener allowing insecure connections

## _download_file_from_source#if:ftp_tls is None and urllib.parse.urlparse(remote_url).scheme == "ftp"/try/except:urllib.error.URLError/if:str(e.reason).lstrip("ftp error: ").startswith(("error_perm", "5")) {lead}
e.reason might not be a string, e.g. socket.gaierror
URLError changed to report original exception in Python 3.10, 3.11 (bpo-43564)

## _download_file_from_source#with:_try_url_open( source_url, timeout=timeout, http_headers=http_headers, ftp_tls=ftp_tls, ssl_context=ssl_context, allow_insecure=allow_insecure, )/assign:is_tty {lead}
If a user has overridden sys.stdout it might not have the
isatty method, in that case assume it's not a tty

## download_file {doc}
Downloads a URL and optionally caches the result.

    It returns the filename of a file containing the URL's contents.
    If ``cache=True`` and the file is present in the cache, just
    returns the filename; if the file had to be downloaded, add it
    to the cache. If ``cache="update"`` always download and add it
    to the cache.

    The cache is effectively a dictionary mapping URLs to files; by default the
    file contains the contents of the URL that is its key, but in practice
    these can be obtained from a mirror (using ``sources``) or imported from
    the local filesystem (using `~import_file_to_cache` or
    `~import_download_cache`).  Regardless, each file is regarded as
    representing the contents of a particular URL, and this URL should be used
    to look them up or otherwise manipulate them.

    The files in the cache directory are named according to a cryptographic
    hash of their URLs (currently MD5, so hackers can cause collisions).
    The modification times on these files normally indicate when they were
    last downloaded from the Internet.

    Parameters
    ----------
    remote_url : str
        The URL of the file to download

    cache : bool or "update", optional
        Whether to cache the contents of remote URLs. If "update",
        always download the remote URL in case there is a new version
        and store the result in the cache.

    show_progress : bool, optional
        Whether to display a progress bar during the download (default
        is `True`). Regardless of this setting, the progress bar is only
        displayed when outputting to a terminal.

    timeout : float, optional
        Timeout for remote requests in seconds (default is the configurable
        `astropy.utils.data.Conf.remote_timeout`).

    sources : list of str, optional
        If provided, a list of URLs to try to obtain the file from. The
        result will be stored under the original URL. The original URL
        will *not* be tried unless it is in this list; this is to prevent
        long waits for a primary server that is known to be inaccessible
        at the moment. If an empty list is passed, then ``download_file``
        will not attempt to connect to the Internet, that is, if the file
        is not in the cache a KeyError will be raised.

    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    http_headers : dict or None
        HTTP request headers to pass into ``urlopen`` if needed. (These headers
        are ignored if the protocol for the ``name_or_obj``/``sources`` entry
        is not a remote HTTP URL.) In the default case (None), the headers are
        ``User-Agent: some_value`` and ``Accept: */*``, where ``some_value``
        is set by ``astropy.utils.data.conf.default_http_user_agent``.

    ssl_context : dict, optional
        Keyword arguments to pass to `ssl.create_default_context` when
        downloading from HTTPS or TLS+FTP sources.  This can be used provide
        alternative paths to root CA certificates.  Additionally, if the key
        ``'certfile'`` and optionally ``'keyfile'`` and ``'password'`` are
        included, they are passed to `ssl.SSLContext.load_cert_chain`.  This
        can be used for performing SSL/TLS client certificate authentication
        for servers that require it.

    allow_insecure : bool, optional
        Allow downloading files over a TLS/SSL connection even when the server
        certificate verification failed.  When set to `True` the potentially
        insecure download is allowed to proceed, but an
        `~astropy.utils.exceptions.AstropyWarning` is issued.  If you are
        frequently getting certificate verification warnings, consider
        installing or upgrading `certifi`_ package, which provides frequently
        updated certificates for common root CAs (i.e., a set similar to those
        used by web browsers).  If installed, Astropy will use it
        automatically.

        .. _certifi: https://pypi.org/project/certifi/

    Returns
    -------
    local_path : str
        Returns the local path that the file was download to.

    Raises
    ------
    urllib.error.URLError
        Whenever there's a problem getting the remote file.
    KeyError
        When a file was requested from the cache but is missing and no
        sources were provided to obtain it from the Internet.

    Notes
    -----
    Because this function returns a filename, another process could run
    `clear_download_cache` before you actually open the file, leaving
    you with a filename that no longer points to a usable file.
    

## download_file#for:source_url in sources/try/break {lead}
Success!

## download_file#for:source_url in sources/try/except:urllib.error.URLError/if:hasattr(e, "reason") and hasattr(e.reason, "errno") and e.reason.errno == 8 {lead}
errno 8 is from SSL "EOF occurred in violation of protocol"

## download_file#for:source_url in sources/else {trail}
No success

## download_file#if:cache~2/try/except:PermissionError/assign:missing_cache {lead}
Cache is readonly, we can't update it

## download_file#if:cache~2/try/except:PermissionError {post}
FIXME: other kinds of cache problem can occur?

## is_url_in_cache {doc}
Check if a download for ``url_key`` is in the cache.

    The provided ``url_key`` will be the name used in the cache. The contents
    may have been downloaded from this URL or from a mirror or they may have
    been provided by the user. See `~download_file` for details.

    Parameters
    ----------
    url_key : str
        The URL retrieved
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.


    Returns
    -------
    in_cache : bool
        `True` if a download for ``url_key`` is in the cache, `False` if not
        or if the cache does not exist at all.

    See Also
    --------
    cache_contents : obtain a dictionary listing everything in the cache
    

## cache_total_size {doc}
Return the total size in bytes of all files in the cache.

## download_files_in_parallel {doc}
Download multiple files in parallel from the given URLs.

    Blocks until all files have downloaded.  The result is a list of
    local file paths corresponding to the given urls.

    The results will be stored in the cache under the values in ``urls`` even
    if they are obtained from some other location via ``sources``. See
    `~download_file` for details.

    Parameters
    ----------
    urls : list of str
        The URLs to retrieve.

    cache : bool or "update", optional
        Whether to use the cache (default is `True`). If "update",
        always download the remote URLs to see if new data is available
        and store the result in cache.

        .. versionchanged:: 4.0
            The default was changed to ``"update"`` and setting it to
            ``False`` will print a Warning and set it to ``"update"`` again,
            because the function will not work properly without cache. Using
            ``True`` will work as expected.

        .. versionchanged:: 3.0
            The default was changed to ``True`` and setting it to ``False``
            will print a Warning and set it to ``True`` again, because the
            function will not work properly without cache.

    show_progress : bool, optional
        Whether to display a progress bar during the download (default
        is `True`)

    timeout : float, optional
        Timeout for each individual requests in seconds (default is the
        configurable `astropy.utils.data.Conf.remote_timeout`).

    sources : dict, optional
        If provided, for each URL a list of URLs to try to obtain the
        file from. The result will be stored under the original URL.
        For any URL in this dictionary, the original URL will *not* be
        tried unless it is in this list; this is to prevent long waits
        for a primary server that is known to be inaccessible at the
        moment.

    multiprocessing_start_method : str, optional
        Useful primarily for testing; if in doubt leave it as the default.
        When using multiprocessing, certain anomalies occur when starting
        processes with the "spawn" method (the only option on Windows);
        other anomalies occur with the "fork" method (the default on
        Linux).

    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    Returns
    -------
    paths : list of str
        The local file paths corresponding to the downloaded URLs.

    Notes
    -----
    If a URL is unreachable, the downloading will grind to a halt and the
    exception will propagate upward, but an unpredictable number of
    files will have been successfully downloaded and will remain in
    the cache.
    

## download_files_in_parallel#if:not cache/call:warn {lead}
See issue #6662, on windows won't work because the files are removed
again before they can be used. On *NIX systems it will behave as if
cache was set to True because multiprocessing cannot insert the items
in the list of to-be-removed files. This could be fixed, but really,
just use the cache, with update_cache if appropriate.

## download_files_in_parallel#assign:combined_urls {lead}
Combine duplicate URLs

## _tempfilestodel {lead}
This is used by download_file and _deltemps to determine the files to delete
when the interpreter exits

## _deltemps#if:_tempfilestodel is not None/while:len(_tempfilestodel) > 0/if:os.path.isfile(fn)/try/except:OSError/pass {lead}
oh well we tried
could be held open by some process, on Windows

## _deltemps#if:_tempfilestodel is not None/while:len(_tempfilestodel) > 0/if:os.path.isfile(fn)/elif:os.path.isdir(fn)/try/except:OSError/pass {lead}
couldn't get rid of it, sorry
could be held open by some process, on Windows

## clear_download_cache {doc}
Clears the data file cache by deleting the local file(s).

    If a URL is provided, it will be the name used in the cache. The contents
    may have been downloaded from this URL or from a mirror or they may have
    been provided by the user. See `~download_file` for details.

    For the purposes of this function, a file can also be identified by a hash
    of its contents or by the filename under which the data is stored (as
    returned by `~download_file`, for example).

    Parameters
    ----------
    hashorurl : str or None
        If None, the whole cache is cleared.  Otherwise, specify
        a hash for the cached file that is supposed to be deleted,
        the full path to a file in the cache that should be deleted,
        or a URL that should be removed from the cache if present.

    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.
    

## clear_download_cache#try~1/except:OSError/assign:msg {lead}
Problem arose when trying to open the cache
Just a warning, though

## clear_download_cache#try~2/if:hashorurl is None/call:_rmtree {lead}
Optional: delete old incompatible caches too

## clear_download_cache#try~2/if:hashorurl is None/else/assign:filepath {lead}
Not a URL, it should be either a filename or a hash

## clear_download_cache#try~2/if:hashorurl is None/else/if:d and f in ["contents", "url"]/assign:filepath {lead}
It's a filename not the hash of a URL
so we want to zap the directory containing the
files "url" and "contents"

## clear_download_cache#try~2/if:hashorurl is None/else/if:os.path.exists(filepath)/elif:len(hashorurl) == 2 * hashlib.md5().digest_size and re.match( r"[0-9a-f]+", hashorurl )/assign:filename {lead}
It's the hash of some file contents, we have to find the right file

## _get_download_cache_loc {doc}
Finds the path to the cache directory and makes them if they don't exist.

    Parameters
    ----------
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    Returns
    -------
    datadir : str
        The path to the data cache directory.
    

## _url_to_dirname#assign:urlobj {lead}
Make domain names case-insensitive
Also makes the http:// case-insensitive

## CacheDamaged {doc}
Record the URL or file that was a problem.
    Using clear_download_cache on the .bad_file or .bad_url attribute,
    whichever is not None, should resolve this particular problem.
    

## check_download_cache {doc}
Do a consistency check on the cache.

    .. note::

        Since v5.0, this function no longer returns anything.

    Because the cache is shared by all versions of ``astropy`` in all virtualenvs
    run by your user, possibly concurrently, it could accumulate problems.
    This could lead to hard-to-debug problems or wasted space. This function
    detects a number of incorrect conditions, including nonexistent files that
    are indexed, files that are indexed but in the wrong place, and, if you
    request it, files whose content does not match the hash that is indexed.

    This function also returns a list of non-indexed files. A few will be
    associated with the shelve object; their exact names depend on the backend
    used but will probably be based on ``urlmap``. The presence of other files
    probably indicates that something has gone wrong and inaccessible files
    have accumulated in the cache. These can be removed with
    :func:`clear_download_cache`, either passing the filename returned here, or
    with no arguments to empty the entire cache and return it to a
    reasonable, if empty, state.

    Parameters
    ----------
    pkgname : str, optional
        The package name to use to locate the download cache, i.e., for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    Raises
    ------
    `~astropy.utils.data.CacheDamaged`
        To indicate a problem with the cache contents; the exception contains
        a ``.bad_files`` attribute containing a set of filenames to allow the
        user to use :func:`clear_download_cache` to remove the offending items.
    OSError, RuntimeError
        To indicate some problem with the cache structure. This may need a full
        :func:`clear_download_cache` to resolve, or may indicate some kind of
        misconfiguration.
    

## _SafeTemporaryDirectory {doc}
Temporary directory context manager.

    This will not raise an exception if the temporary directory goes away
    before it's supposed to be deleted. Specifically, what is deleted will
    be the directory *name* produced; if no such directory exists, no
    exception will be raised.

    It would be safer to delete it only if it's really the same directory
    - checked by file descriptor - and if it's still called the same thing.
    But that opens a platform-specific can of worms.

    It would also be more robust to use ExitStack and TemporaryDirectory,
    which is more aggressive about removing readonly things.
    

## _rmtree {doc}
More-atomic rmtree. Ignores missing directory.

## _rmtree#with:TemporaryDirectory( prefix="rmtree-", dir=os.path.dirname(os.path.abspath(path)) )/if:replace is not None/try/except:FileExistsError/pass {lead}
already there, fine

## _rmtree#with:TemporaryDirectory( prefix="rmtree-", dir=os.path.dirname(os.path.abspath(path)) )/if:replace is not None/try/except:OSError/if:e.errno == errno.ENOTEMPTY/pass {lead}
already there, fine

## import_file_to_cache {doc}
Import the on-disk file specified by filename to the cache.

    The provided ``url_key`` will be the name used in the cache. The file
    should contain the contents of this URL, at least notionally (the URL may
    be temporarily or permanently unavailable). It is using ``url_key`` that
    users will request these contents from the cache. See :func:`download_file` for
    details.

    If ``url_key`` already exists in the cache, it will be updated to point to
    these imported contents, and its old contents will be deleted from the
    cache.

    Parameters
    ----------
    url_key : str
        The key to index the file under. This should probably be
        the URL where the file was located, though if you obtained
        it from a mirror you should use the URL of the primary
        location.
    filename : str
        The file whose contents you want to import.
    remove_original : bool
        Whether to remove the original file (``filename``) once import is
        complete.
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.
    replace : boolean, optional
        Whether or not to replace an existing object in the cache, if one exists.
        If replacement is not requested but the object exists, silently pass.
    

## import_file_to_cache#with:_SafeTemporaryDirectory(prefix="temp_dir", dir=cache_dir)/call:shutil.copy {lead}
Make sure we're on the same filesystem
This will raise an exception if the url_key doesn't turn into a valid filename

## import_file_to_cache#with:_SafeTemporaryDirectory(prefix="temp_dir", dir=cache_dir)/if:replace/else/try/except:FileExistsError/pass {lead}
already there, fine

## import_file_to_cache#with:_SafeTemporaryDirectory(prefix="temp_dir", dir=cache_dir)/if:replace/else/try/except:OSError/if:e.errno == errno.ENOTEMPTY/pass {lead}
already there, fine

## get_cached_urls {doc}

    Get the list of URLs in the cache. Especially useful for looking up what
    files are stored in your cache when you don't have internet access.

    The listed URLs are the keys programs should use to access the file
    contents, but those contents may have actually been obtained from a mirror.
    See `~download_file` for details.

    Parameters
    ----------
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    Returns
    -------
    cached_urls : list
        List of cached URLs.

    See Also
    --------
    cache_contents : obtain a dictionary listing everything in the cache
    

## cache_contents {doc}
Obtain a dict mapping cached URLs to filenames.

    This dictionary is a read-only snapshot of the state of the cache when this
    function was called. If other processes are actively working with the
    cache, it is possible for them to delete files that are listed in this
    dictionary. Use with some caution if you are working on a system that is
    busy with many running astropy processes, although the same issues apply to
    most functions in this module.
    

## export_download_cache {doc}
Exports the cache contents as a ZIP file.

    Parameters
    ----------
    filename_or_obj : str or file-like
        Where to put the created ZIP file. Must be something the zipfile
        module can write to.
    urls : iterable of str or None
        The URLs to include in the exported cache. The default is all
        URLs currently in the cache. If a URL is included in this list
        but is not currently in the cache, a KeyError will be raised.
        To ensure that all are in the cache use `~download_file`
        or `~download_files_in_parallel`.
    overwrite : bool, optional
        If filename_or_obj is a filename that exists, it will only be
        overwritten if this is True.
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    See Also
    --------
    import_download_cache : import the contents of such a ZIP file
    import_file_to_cache : import a single file directly
    

## export_download_cache#with:zipfile.ZipFile(filename_or_obj, "w" if overwrite else "x")/for:u in urls/assign:z_fn {lead}
Do not use os.path.join because ZIP files want
"/" on all platforms

## import_download_cache {doc}
Imports the contents of a ZIP file into the cache.

    Each member of the ZIP file should be named by a quoted version of the
    URL whose contents it stores. These names are decoded with
    :func:`~urllib.parse.unquote`.

    Parameters
    ----------
    filename_or_obj : str or file-like
        Where the stored ZIP file is. Must be something the :mod:`~zipfile`
        module can read from.
    urls : set of str or list of str or None
        The URLs to import from the ZIP file. The default is all
        URLs in the file.
    update_cache : bool, optional
        If True, any entry in the ZIP file will overwrite the value in the
        cache; if False, leave untouched any entry already in the cache.
    pkgname : `str`, optional
        The package name to use to locate the download cache. i.e. for
        ``pkgname='astropy'`` the default cache location is
        ``~/.astropy/cache``.

    See Also
    --------
    export_download_cache : export the contents the cache to of such a ZIP file
    import_file_to_cache : import a single file directly
    

## import_download_cache#with:zipfile.ZipFile(filename_or_obj, "r") as z, TemporaryDirectory()/for:i, zf in enumerate(z.infolist())/if:urls is not None and url not in urls {lead}
FIXME(aarchiba): do we want some kind of validation on this URL?
urllib.parse might do something sensible...but what URLs might
they have?
is_url in this file is probably a good check, not just here
but throughout this file.
