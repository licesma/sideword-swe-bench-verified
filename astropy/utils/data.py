

import atexit
import contextlib
import errno
import fnmatch
import ftplib
import functools
import hashlib
import io
import os
import re
import shutil

import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from tempfile import NamedTemporaryFile, TemporaryDirectory, gettempdir, mkdtemp
from warnings import warn

try:
    import certifi
except ImportError:
    certifi = None

import astropy.config.paths
from astropy import config as _config
from astropy.utils.compat.optional_deps import HAS_FSSPEC
from astropy.utils.exceptions import AstropyWarning
from astropy.utils.introspection import find_current_module, resolve_name

__all__ = [
    "Conf",
    "conf",
    "download_file",
    "download_files_in_parallel",
    "get_readable_fileobj",
    "get_pkg_data_fileobj",
    "get_pkg_data_filename",
    "get_pkg_data_contents",
    "get_pkg_data_fileobjs",
    "get_pkg_data_filenames",
    "get_pkg_data_path",
    "is_url",
    "is_url_in_cache",
    "get_cached_urls",
    "cache_total_size",
    "cache_contents",
    "export_download_cache",
    "import_download_cache",
    "import_file_to_cache",
    "check_download_cache",
    "clear_download_cache",
    "compute_hash",
    "get_free_space_in_dir",
    "check_free_space_in_dir",
    "get_file_contents",
    "CacheMissingWarning",
    "CacheDamaged",
]

_dataurls_to_alias = {}


class _NonClosingBufferedReader(io.BufferedReader):
    def __del__(self):
        try:
            self.detach()
        except Exception:
            pass


class _NonClosingTextIOWrapper(io.TextIOWrapper):
    def __del__(self):
        try:
            self.detach()
        except Exception:
            pass


class Conf(_config.ConfigNamespace):

    dataurl = _config.ConfigItem(
        "http://data.astropy.org/", "Primary URL for astropy remote data site."
    )
    dataurl_mirror = _config.ConfigItem(
        "http://www.astropy.org/astropy-data/",
        "Mirror URL for astropy remote data site.",
    )
    default_http_user_agent = _config.ConfigItem(
        "astropy",
        "Default User-Agent for HTTP request headers. This can be overwritten "
        "for a particular call via http_headers option, where available. "
        "This only provides the default value when not set by https_headers.",
    )
    remote_timeout = _config.ConfigItem(
        10.0,
        "Time to wait for remote data queries (in seconds).",
        aliases=["astropy.coordinates.name_resolve.name_resolve_timeout"],
    )
    allow_internet = _config.ConfigItem(
        True, "If False, prevents any attempt to download from Internet."
    )
    compute_hash_block_size = _config.ConfigItem(
        2**16, "Block size for computing file hashes."
    )
    download_block_size = _config.ConfigItem(
        2**16, "Number of bytes of remote data to download per step."
    )
    delete_temporary_downloads_at_exit = _config.ConfigItem(
        True,
        "If True, temporary download files created when the cache is "
        "inaccessible will be deleted at the end of the python session.",
    )


conf = Conf()


class CacheMissingWarning(AstropyWarning):
    pass


def is_url(string):
    url = urllib.parse.urlparse(string)
    return url.scheme.lower() in ["http", "https", "ftp", "sftp", "ssh", "file"]


_is_url = is_url


def _requires_fsspec(url):
    return isinstance(url, str) and url.startswith(("s3://", "gs://"))


def _is_inside(path, parent_path):
    return os.path.abspath(path).startswith(
        os.path.abspath(parent_path)
    ) or os.path.realpath(path).startswith(os.path.realpath(parent_path))


@contextlib.contextmanager
def get_readable_fileobj(
    name_or_obj,
    encoding=None,
    cache=False,
    show_progress=True,
    remote_timeout=None,
    sources=None,
    http_headers=None,
    *,
    use_fsspec=None,
    fsspec_kwargs=None,
    close_files=True,
):

    close_fds = []
    delete_fds = []

    if remote_timeout is None:
        remote_timeout = conf.remote_timeout

    if use_fsspec is None and _requires_fsspec(name_or_obj):
        use_fsspec = True

    if use_fsspec:
        if not isinstance(name_or_obj, str):
            raise TypeError("`name_or_obj` must be a string when `use_fsspec=True`")
        if fsspec_kwargs is None:
            fsspec_kwargs = {}

    if isinstance(name_or_obj, os.PathLike):
        name_or_obj = os.fspath(name_or_obj)

    if isinstance(name_or_obj, str):
        if use_fsspec:
            if not HAS_FSSPEC:
                raise ModuleNotFoundError("please install `fsspec` to open this file")
            import fsspec

            openfileobj = fsspec.open(name_or_obj, **fsspec_kwargs)
            close_fds.append(openfileobj)
            fileobj = openfileobj.open()
            close_fds.append(fileobj)
        else:
            is_url = _is_url(name_or_obj)
            if is_url:
                name_or_obj = download_file(
                    name_or_obj,
                    cache=cache,
                    show_progress=show_progress,
                    timeout=remote_timeout,
                    sources=sources,
                    http_headers=http_headers,
                )
            fileobj = io.FileIO(name_or_obj, "r")
            if is_url and not cache:
                delete_fds.append(fileobj)
            close_fds.append(fileobj)
    else:
        fileobj = name_or_obj

    if not hasattr(fileobj, "seek"):
        try:
            fileobj = io.BytesIO(fileobj.read_binary())
        except AttributeError:
            fileobj = io.BytesIO(fileobj.read())

    signature = fileobj.read(4)
    fileobj.seek(0)

    if signature[:3] == b"\x1f\x8b\x08":
        import struct

        try:
            import gzip

            fileobj_new = gzip.GzipFile(fileobj=fileobj, mode="rb")
            fileobj_new.read(1)
        except (OSError, EOFError, struct.error):
            fileobj.seek(0)
            fileobj_new.close()
        else:
            fileobj_new.seek(0)
            fileobj = fileobj_new
    elif signature[:3] == b"BZh":
        try:
            import bz2
        except ImportError:
            for fd in close_fds:
                fd.close()
            raise ModuleNotFoundError(
                "This Python installation does not provide the bz2 module."
            )
        try:
            with NamedTemporaryFile("wb", delete=False) as tmp:
                tmp.write(fileobj.read())
                tmp.close()
                fileobj_new = bz2.BZ2File(tmp.name, mode="rb")
            fileobj_new.read(1)
        except OSError:
            fileobj.seek(0)
            fileobj_new.close()
        else:
            fileobj_new.seek(0)
            close_fds.append(fileobj_new)
            fileobj = fileobj_new
    elif signature[:3] == b"\xfd7z":
        try:
            import lzma

            fileobj_new = lzma.LZMAFile(fileobj, mode="rb")
            fileobj_new.read(1)
        except ImportError:
            for fd in close_fds:
                fd.close()
            raise ModuleNotFoundError(
                "This Python installation does not provide the lzma module."
            )
        except (OSError, EOFError):
            fileobj.seek(0)
            fileobj_new.close()
        else:
            fileobj_new.seek(0)
            fileobj = fileobj_new


    needs_textio_wrapper = encoding != "binary"

    if needs_textio_wrapper:
        try:
            import bz2
        except ImportError:
            pass
        else:
            if isinstance(fileobj, bz2.BZ2File):
                tmp = NamedTemporaryFile("wb", delete=False)
                data = fileobj.read()
                tmp.write(data)
                tmp.close()
                delete_fds.append(tmp)

                fileobj = io.FileIO(tmp.name, "r")
                close_fds.append(fileobj)

        fileobj = _NonClosingBufferedReader(fileobj)
        fileobj = _NonClosingTextIOWrapper(fileobj, encoding=encoding)


        fileobj.seek(0)

    try:
        yield fileobj
    finally:
        if close_files:
            for fd in close_fds:
                fd.close()
        for fd in delete_fds:
            os.remove(fd.name)


def get_file_contents(*args, **kwargs):
    with get_readable_fileobj(*args, **kwargs) as f:
        return f.read()


@contextlib.contextmanager
def get_pkg_data_fileobj(data_name, package=None, encoding=None, cache=True):
    """
    Retrieves a data file from the standard locations for the package and
    provides the file as a file-like object that reads bytes.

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

    package : str, optional
        If specified, look for a file relative to the given package, rather
        than the default of looking relative to the calling module's package.

    encoding : str, optional
        When `None` (default), returns a file-like object with a
        ``read`` method returns `str` (``unicode``) objects, using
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
    fileobj : file-like
        An object with the contents of the data file available via
        ``read`` function.  Can be used as part of a ``with`` statement,
        automatically closing itself after the ``with`` block.

    Raises
    ------
    urllib.error.URLError
        If a remote file cannot be found.
    OSError
        If problems occur writing or reading a local file.

    Examples
    --------
    This will retrieve a data file and its contents for the `astropy.wcs`
    tests::

        >>> from astropy.utils.data import get_pkg_data_fileobj
        >>> with get_pkg_data_fileobj('data/3d_cd.hdr',
        ...                           package='astropy.wcs.tests') as fobj:
        ...     fcontents = fobj.read()
        ...

    This next example would download a data file from the astropy data server
    because the ``allsky/allsky_rosat.fits`` file is not present in the
    source distribution.  It will also save the file locally so the
    next time it is accessed it won't need to be downloaded.::

        >>> from astropy.utils.data import get_pkg_data_fileobj
        >>> with get_pkg_data_fileobj('allsky/allsky_rosat.fits',
        ...                           encoding='binary') as fobj:  # doctest: +REMOTE_DATA +IGNORE_OUTPUT
        ...     fcontents = fobj.read()
        ...
        Downloading http://data.astropy.org/allsky/allsky_rosat.fits [Done]

    This does the same thing but does *not* cache it locally::

        >>> with get_pkg_data_fileobj('allsky/allsky_rosat.fits',
        ...                           encoding='binary', cache=False) as fobj:  # doctest: +REMOTE_DATA +IGNORE_OUTPUT
        ...     fcontents = fobj.read()
        ...
        Downloading http://data.astropy.org/allsky/allsky_rosat.fits [Done]

    See Also
    --------
    get_pkg_data_contents : returns the contents of a file or url as a bytes object
    get_pkg_data_filename : returns a local name for a file containing the data
    """
    datafn = get_pkg_data_path(data_name, package=package)
    if os.path.isdir(datafn):
        raise OSError(
            "Tried to access a data file that's actually a package data directory"
        )
    elif os.path.isfile(datafn):
        with get_readable_fileobj(datafn, encoding=encoding) as fileobj:
            yield fileobj
    else:
        with get_readable_fileobj(
            conf.dataurl + data_name,
            encoding=encoding,
            cache=cache,
            sources=[conf.dataurl + data_name, conf.dataurl_mirror + data_name],
        ) as fileobj:
            fileobj.read(1)
            fileobj.seek(0)
            yield fileobj


def get_pkg_data_filename(
    data_name, package=None, show_progress=True, remote_timeout=None
):
    """
    Retrieves a data file from the standard locations for the package and
    provides a local filename for the data.

    This function is similar to `get_pkg_data_fileobj` but returns the
    file *name* instead of a readable file-like object.  This means
    that this function must always cache remote files locally, unlike
    `get_pkg_data_fileobj`.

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

    package : str, optional
        If specified, look for a file relative to the given package, rather
        than the default of looking relative to the calling module's package.

    show_progress : bool, optional
        Whether to display a progress bar if the file is downloaded
        from a remote server.  Default is `True`.

    remote_timeout : float
        Timeout for the requests in seconds (default is the
        configurable `astropy.utils.data.Conf.remote_timeout`).

    Raises
    ------
    urllib.error.URLError
        If a remote file cannot be found.
    OSError
        If problems occur writing or reading a local file.

    Returns
    -------
    filename : str
        A file path on the local file system corresponding to the data
        requested in ``data_name``.

    Examples
    --------
    This will retrieve the contents of the data file for the `astropy.wcs`
    tests::

        >>> from astropy.utils.data import get_pkg_data_filename
        >>> fn = get_pkg_data_filename('data/3d_cd.hdr',
        ...                            package='astropy.wcs.tests')
        >>> with open(fn) as f:
        ...     fcontents = f.read()
        ...

    This retrieves a data file by hash either locally or from the astropy data
    server::

        >>> from astropy.utils.data import get_pkg_data_filename
        >>> fn = get_pkg_data_filename('hash/34c33b3eb0d56eb9462003af249eff28')  # doctest: +SKIP
        >>> with open(fn) as f:
        ...     fcontents = f.read()
        ...

    See Also
    --------
    get_pkg_data_contents : returns the contents of a file or url as a bytes object
    get_pkg_data_fileobj : returns a file-like object with the data
    """
    if remote_timeout is None:
        remote_timeout = conf.remote_timeout

    if data_name.startswith("hash/"):
        hashfn = _find_hash_fn(data_name[5:])

        if hashfn is None:
            return download_file(
                conf.dataurl + data_name,
                cache=True,
                show_progress=show_progress,
                timeout=remote_timeout,
                sources=[conf.dataurl + data_name, conf.dataurl_mirror + data_name],
            )
        else:
            return hashfn
    else:
        fs_path = os.path.normpath(data_name)
        datafn = get_pkg_data_path(fs_path, package=package)
        if os.path.isdir(datafn):
            raise OSError(
                "Tried to access a data file that's actually a package data directory"
            )
        elif os.path.isfile(datafn):
            return datafn
        else:
            return download_file(
                conf.dataurl + data_name,
                cache=True,
                show_progress=show_progress,
                timeout=remote_timeout,
                sources=[conf.dataurl + data_name, conf.dataurl_mirror + data_name],
            )


def get_pkg_data_contents(data_name, package=None, encoding=None, cache=True):
    with get_pkg_data_fileobj(
        data_name, package=package, encoding=encoding, cache=cache
    ) as fd:
        contents = fd.read()
    return contents


def get_pkg_data_filenames(datadir, package=None, pattern="*"):
    """
    Returns the path of all of the data files in a given directory
    that match a given glob pattern.

    Parameters
    ----------
    datadir : str
        Name/location of the desired data files.  One of the following:

            * The name of a directory included in the source
              distribution.  The path is relative to the module
              calling this function.  For example, if calling from
              ``astropy.pkname``, use ``'data'`` to get the
              files in ``astropy/pkgname/data``.
            * Remote URLs are not currently supported.

    package : str, optional
        If specified, look for a file relative to the given package, rather
        than the default of looking relative to the calling module's package.

    pattern : str, optional
        A UNIX-style filename glob pattern to match files.  See the
        `glob` module in the standard library for more information.
        By default, matches all files.

    Returns
    -------
    filenames : iterator of str
        Paths on the local filesystem in *datadir* matching *pattern*.

    Examples
    --------
    This will retrieve the contents of the data file for the `astropy.wcs`
    tests::

        >>> from astropy.utils.data import get_pkg_data_filenames
        >>> for fn in get_pkg_data_filenames('data/maps', 'astropy.wcs.tests',
        ...                                  '*.hdr'):
        ...     with open(fn) as f:
        ...         fcontents = f.read()
        ...
    """
    path = get_pkg_data_path(datadir, package=package)
    if os.path.isfile(path):
        raise OSError(
            "Tried to access a data directory that's actually a package data file"
        )
    elif os.path.isdir(path):
        for filename in os.listdir(path):
            if fnmatch.fnmatch(filename, pattern):
                yield os.path.join(path, filename)
    else:
        raise OSError("Path not found")


def get_pkg_data_fileobjs(datadir, package=None, pattern="*", encoding=None):
    """
    Returns readable file objects for all of the data files in a given
    directory that match a given glob pattern.

    Parameters
    ----------
    datadir : str
        Name/location of the desired data files.  One of the following:

            * The name of a directory included in the source
              distribution.  The path is relative to the module
              calling this function.  For example, if calling from
              ``astropy.pkname``, use ``'data'`` to get the
              files in ``astropy/pkgname/data``
            * Remote URLs are not currently supported

    package : str, optional
        If specified, look for a file relative to the given package, rather
        than the default of looking relative to the calling module's package.

    pattern : str, optional
        A UNIX-style filename glob pattern to match files.  See the
        `glob` module in the standard library for more information.
        By default, matches all files.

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

    Returns
    -------
    fileobjs : iterator of file object
        File objects for each of the files on the local filesystem in
        *datadir* matching *pattern*.

    Examples
    --------
    This will retrieve the contents of the data file for the `astropy.wcs`
    tests::

        >>> from astropy.utils.data import get_pkg_data_filenames
        >>> for fd in get_pkg_data_fileobjs('data/maps', 'astropy.wcs.tests',
        ...                                 '*.hdr'):
        ...     fcontents = fd.read()
        ...
    """
    for fn in get_pkg_data_filenames(datadir, package=package, pattern=pattern):
        with get_readable_fileobj(fn, encoding=encoding) as fd:
            yield fd


def compute_hash(localfn):
    with open(localfn, "rb") as f:
        h = hashlib.md5()
        block = f.read(conf.compute_hash_block_size)
        while block:
            h.update(block)
            block = f.read(conf.compute_hash_block_size)

    return h.hexdigest()


def get_pkg_data_path(*path, package=None):
    if package is None:
        module = find_current_module(1, finddiff=["astropy.utils.data", "contextlib"])
        if module is None:
            return os.path.join(*path)

        if not hasattr(module, "__package__") or not module.__package__:
            if "." in module.__name__:
                package = module.__name__.rpartition(".")[0]
            else:
                package = module.__name__
        else:
            package = module.__package__
    else:
        module = resolve_name(package)

    module_path = os.path.dirname(module.__file__)
    full_path = os.path.join(module_path, *path)

    rootpkgname = package.partition(".")[0]
    rootpkg = resolve_name(rootpkgname)
    root_dir = os.path.dirname(rootpkg.__file__)
    if not _is_inside(full_path, root_dir):
        raise RuntimeError(
            f"attempted to get a local data file outside of the {rootpkgname} tree."
        )

    return full_path


def _find_hash_fn(hexdigest, pkgname="astropy"):
    for v in cache_contents(pkgname=pkgname).values():
        if compute_hash(v) == hexdigest:
            return v
    return None


def get_free_space_in_dir(path, unit=False):
    if not os.path.isdir(path):
        raise OSError(
            "Can only determine free space associated with directories, not files."
        )
    free_space = shutil.disk_usage(path).free
    if unit:
        from astropy import units as u

        if unit is True:
            unit = u.byte
        free_space = u.Quantity(free_space, u.byte).to(unit)
    return free_space


def check_free_space_in_dir(path, size):
    space = get_free_space_in_dir(path, unit=getattr(size, "unit", False))
    if space < size:
        from astropy.utils.console import human_file_size

        raise OSError(
            f"Not enough free space in {path} "
            f"to download a {human_file_size(size)} file, "
            f"only {human_file_size(space)} left"
        )


class _ftptlswrapper(urllib.request.ftpwrapper):
    def init(self):
        self.busy = 0
        self.ftp = ftplib.FTP_TLS()
        self.ftp.connect(self.host, self.port, self.timeout)
        self.ftp.login(self.user, self.passwd)
        self.ftp.prot_p()
        _target = "/".join(self.dirs)
        self.ftp.cwd(_target)


class _FTPTLSHandler(urllib.request.FTPHandler):
    def connect_ftp(self, user, passwd, host, port, dirs, timeout):
        return _ftptlswrapper(user, passwd, host, port, dirs, timeout, persistent=False)


@functools.lru_cache
def _build_urlopener(ftp_tls=False, ssl_context=None, allow_insecure=False):
    import ssl

    ssl_context = dict(it for it in ssl_context) if ssl_context else {}
    cert_chain = {}
    if "certfile" in ssl_context:
        cert_chain.update(
            {
                "certfile": ssl_context.pop("certfile"),
                "keyfile": ssl_context.pop("keyfile", None),
                "password": ssl_context.pop("password", None),
            }
        )
    elif "password" in ssl_context or "keyfile" in ssl_context:
        raise ValueError(
            "passing 'keyfile' or 'password' in the ssl_context argument "
            "requires passing 'certfile' as well"
        )

    if "cafile" not in ssl_context and certifi is not None:
        ssl_context["cafile"] = certifi.where()

    ssl_context = ssl.create_default_context(**ssl_context)

    if allow_insecure:
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

    if cert_chain:
        ssl_context.load_cert_chain(**cert_chain)

    https_handler = urllib.request.HTTPSHandler(context=ssl_context)

    if ftp_tls:
        urlopener = urllib.request.build_opener(_FTPTLSHandler(), https_handler)
    else:
        urlopener = urllib.request.build_opener(https_handler)

    return urlopener


def _try_url_open(
    source_url,
    timeout=None,
    http_headers=None,
    ftp_tls=False,
    ssl_context=None,
    allow_insecure=False,
):
    import ssl

    ssl_context = frozenset(ssl_context.items() if ssl_context else [])
    urlopener = _build_urlopener(
        ftp_tls=ftp_tls, ssl_context=ssl_context, allow_insecure=False
    )
    req = urllib.request.Request(source_url, headers=http_headers)

    try:
        return urlopener.open(req, timeout=timeout)
    except urllib.error.URLError as exc:
        reason = exc.reason
        if (
            isinstance(reason, ssl.SSLError)
            and reason.reason == "CERTIFICATE_VERIFY_FAILED"
        ):
            msg = (
                f"Verification of TLS/SSL certificate at {source_url} "
                "failed: this can mean either the server is "
                "misconfigured or your local root CA certificates are "
                "out-of-date; in the latter case this can usually be "
                'addressed by installing the Python package "certifi" '
                "(see the documentation for astropy.utils.data.download_url)"
            )
            if not allow_insecure:
                msg += (
                    " or in both cases you can work around this by "
                    "passing allow_insecure=True, but only if you "
                    "understand the implications; the original error "
                    f"was: {reason}"
                )
                raise urllib.error.URLError(msg)
            else:
                msg += ". Re-trying with allow_insecure=True."
                warn(msg, AstropyWarning)
                urlopener = _build_urlopener(
                    ftp_tls=ftp_tls, ssl_context=ssl_context, allow_insecure=True
                )
                return urlopener.open(req, timeout=timeout)

        raise


def _download_file_from_source(
    source_url,
    show_progress=True,
    timeout=None,
    remote_url=None,
    cache=False,
    pkgname="astropy",
    http_headers=None,
    ftp_tls=None,
    ssl_context=None,
    allow_insecure=False,
):
    from astropy.utils.console import ProgressBarOrSpinner

    if not conf.allow_internet:
        raise urllib.error.URLError(
            f"URL {remote_url} was supposed to be downloaded but "
            f"allow_internet is {conf.allow_internet}; "
            "if this is unexpected check the astropy.cfg file for the option "
            "allow_internet"
        )

    if remote_url is None:
        remote_url = source_url
    if http_headers is None:
        http_headers = {}

    if ftp_tls is None and urllib.parse.urlparse(remote_url).scheme == "ftp":
        try:
            return _download_file_from_source(
                source_url,
                show_progress=show_progress,
                timeout=timeout,
                remote_url=remote_url,
                cache=cache,
                pkgname=pkgname,
                http_headers=http_headers,
                ftp_tls=False,
            )
        except urllib.error.URLError as e:
            if str(e.reason).lstrip("ftp error: ").startswith(("error_perm", "5")):
                ftp_tls = True
            else:
                raise

    with _try_url_open(
        source_url,
        timeout=timeout,
        http_headers=http_headers,
        ftp_tls=ftp_tls,
        ssl_context=ssl_context,
        allow_insecure=allow_insecure,
    ) as remote:
        info = remote.info()
        try:
            size = int(info["Content-Length"])
        except (KeyError, ValueError, TypeError):
            size = None

        if size is not None:
            check_free_space_in_dir(gettempdir(), size)
            if cache:
                dldir = _get_download_cache_loc(pkgname)
                check_free_space_in_dir(dldir, size)

        is_tty = hasattr(sys.stdout, "isatty") and sys.stdout.isatty()
        if show_progress and is_tty:
            progress_stream = sys.stdout
        else:
            progress_stream = io.StringIO()

        if source_url == remote_url:
            dlmsg = f"Downloading {remote_url}"
        else:
            dlmsg = f"Downloading {remote_url} from {source_url}"
        with ProgressBarOrSpinner(size, dlmsg, file=progress_stream) as p:
            with NamedTemporaryFile(
                prefix=f"astropy-download-{os.getpid()}-", delete=False
            ) as f:
                try:
                    bytes_read = 0
                    block = remote.read(conf.download_block_size)
                    while block:
                        f.write(block)
                        bytes_read += len(block)
                        p.update(bytes_read)
                        block = remote.read(conf.download_block_size)
                        if size is not None and bytes_read > size:
                            raise urllib.error.URLError(
                                f"File was supposed to be {size} bytes but "
                                f"server provides more, at least {bytes_read} "
                                "bytes. Download failed."
                            )
                    if size is not None and bytes_read < size:
                        raise urllib.error.ContentTooShortError(
                            f"File was supposed to be {size} bytes but we "
                            f"only got {bytes_read} bytes. Download failed.",
                            content=None,
                        )
                except BaseException:
                    if os.path.exists(f.name):
                        try:
                            os.remove(f.name)
                        except OSError:
                            pass
                    raise
    return f.name


def download_file(
    remote_url,
    cache=False,
    show_progress=True,
    timeout=None,
    sources=None,
    pkgname="astropy",
    http_headers=None,
    ssl_context=None,
    allow_insecure=False,
):
    if timeout is None:
        timeout = conf.remote_timeout
    if sources is None:
        sources = [remote_url]
    if http_headers is None:
        http_headers = {"User-Agent": conf.default_http_user_agent, "Accept": "*/*"}

    missing_cache = ""

    url_key = remote_url

    if cache:
        try:
            dldir = _get_download_cache_loc(pkgname)
        except OSError as e:
            cache = False
            missing_cache = (
                f"Cache directory cannot be read or created ({e}), "
                "providing data in temporary file instead."
            )
        else:
            if cache == "update":
                pass
            elif isinstance(cache, str):
                raise ValueError(
                    f"Cache value '{cache}' was requested but "
                    "'update' is the only recognized string; "
                    "otherwise use a boolean"
                )
            else:
                filename = os.path.join(dldir, _url_to_dirname(url_key), "contents")
                if os.path.exists(filename):
                    return os.path.abspath(filename)

    errors = {}
    for source_url in sources:
        try:
            f_name = _download_file_from_source(
                source_url,
                timeout=timeout,
                show_progress=show_progress,
                cache=cache,
                remote_url=remote_url,
                pkgname=pkgname,
                http_headers=http_headers,
                ssl_context=ssl_context,
                allow_insecure=allow_insecure,
            )
            break

        except urllib.error.URLError as e:
            if (
                hasattr(e, "reason")
                and hasattr(e.reason, "errno")
                and e.reason.errno == 8
            ):
                e.reason.strerror = f"{e.reason.strerror}. requested URL: {remote_url}"
                e.reason.args = (e.reason.errno, e.reason.strerror)
            errors[source_url] = e
    else:
        if not sources:
            raise KeyError(
                f"No sources listed and file {remote_url} not in cache! "
                "Please include primary URL in sources if you want it to be "
                "included as a valid source."
            )
        elif len(sources) == 1:
            raise errors[sources[0]]
        else:
            raise urllib.error.URLError(
                f"Unable to open any source! Exceptions were {errors}"
            ) from errors[sources[0]]

    if cache:
        try:
            return import_file_to_cache(
                url_key,
                f_name,
                remove_original=True,
                replace=(cache == "update"),
                pkgname=pkgname,
            )
        except PermissionError as e:
            missing_cache = (
                f"Cache directory appears to be read-only ({e}), unable to import "
                f"downloaded file, providing data in temporary file {f_name} "
                "instead."
            )

    if missing_cache:
        warn(CacheMissingWarning(missing_cache, f_name))
    if conf.delete_temporary_downloads_at_exit:
        global _tempfilestodel
        _tempfilestodel.append(f_name)
    return os.path.abspath(f_name)


def is_url_in_cache(url_key, pkgname="astropy"):
    try:
        dldir = _get_download_cache_loc(pkgname)
    except OSError:
        return False
    filename = os.path.join(dldir, _url_to_dirname(url_key), "contents")
    return os.path.exists(filename)


def cache_total_size(pkgname="astropy"):
    size = 0
    dldir = _get_download_cache_loc(pkgname=pkgname)
    for root, dirs, files in os.walk(dldir):
        size += sum(os.path.getsize(os.path.join(root, name)) for name in files)
    return size


def _do_download_files_in_parallel(kwargs):
    with astropy.config.paths.set_temp_config(kwargs.pop("temp_config")):
        with astropy.config.paths.set_temp_cache(kwargs.pop("temp_cache")):
            return download_file(**kwargs)


def download_files_in_parallel(
    urls,
    cache="update",
    show_progress=True,
    timeout=None,
    sources=None,
    multiprocessing_start_method=None,
    pkgname="astropy",
):
    from .console import ProgressBar

    if timeout is None:
        timeout = conf.remote_timeout
    if sources is None:
        sources = {}

    if not cache:
        warn(
            "Disabling the cache does not work because of multiprocessing, "
            'it will be set to ``"update"``. You may need to manually remove '
            "the cached files with clear_download_cache() afterwards.",
            AstropyWarning,
        )
        cache = "update"

    if show_progress:
        progress = sys.stdout
    else:
        progress = io.BytesIO()

    combined_urls = list(set(urls))
    combined_paths = ProgressBar.map(
        _do_download_files_in_parallel,
        [
            dict(
                remote_url=u,
                cache=cache,
                show_progress=False,
                timeout=timeout,
                sources=sources.get(u, None),
                pkgname=pkgname,
                temp_cache=astropy.config.paths.set_temp_cache._temp_path,
                temp_config=astropy.config.paths.set_temp_config._temp_path,
            )
            for u in combined_urls
        ],
        file=progress,
        multiprocess=True,
        multiprocessing_start_method=multiprocessing_start_method,
    )
    paths = []
    for url in urls:
        paths.append(combined_paths[combined_urls.index(url)])
    return paths


_tempfilestodel = []


@atexit.register
def _deltemps():
    global _tempfilestodel

    if _tempfilestodel is not None:
        while len(_tempfilestodel) > 0:
            fn = _tempfilestodel.pop()
            if os.path.isfile(fn):
                try:
                    os.remove(fn)
                except OSError:
                    pass
            elif os.path.isdir(fn):
                try:
                    shutil.rmtree(fn)
                except OSError:
                    pass


def clear_download_cache(hashorurl=None, pkgname="astropy"):
    try:
        dldir = _get_download_cache_loc(pkgname)
    except OSError as e:
        msg = "Not clearing data cache - cache inaccessible due to "
        estr = "" if len(e.args) < 1 else (": " + str(e))
        warn(CacheMissingWarning(msg + e.__class__.__name__ + estr))
        return
    try:
        if hashorurl is None:
            _rmtree(dldir)
        elif _is_url(hashorurl):
            filepath = os.path.join(dldir, _url_to_dirname(hashorurl))
            _rmtree(filepath)
        else:
            filepath = os.path.join(dldir, hashorurl)
            rp = os.path.relpath(filepath, dldir)
            if rp.startswith(".."):
                raise RuntimeError(
                    "attempted to use clear_download_cache on the path "
                    f"{filepath} outside the data cache directory {dldir}"
                )
            d, f = os.path.split(rp)
            if d and f in ["contents", "url"]:
                filepath = os.path.join(dldir, d)
            if os.path.exists(filepath):
                _rmtree(filepath)
            elif len(hashorurl) == 2 * hashlib.md5().digest_size and re.match(
                r"[0-9a-f]+", hashorurl
            ):
                filename = _find_hash_fn(hashorurl)
                if filename is not None:
                    clear_download_cache(filename)
    except OSError as e:
        msg = "Not clearing data from cache - problem arose "
        estr = "" if len(e.args) < 1 else (": " + str(e))
        warn(CacheMissingWarning(msg + e.__class__.__name__ + estr))


def _get_download_cache_loc(pkgname="astropy"):
    try:
        datadir = os.path.join(
            astropy.config.paths.get_cache_dir(pkgname), "download", "url"
        )

        if not os.path.exists(datadir):
            try:
                os.makedirs(datadir)
            except OSError:
                if not os.path.exists(datadir):
                    raise
        elif not os.path.isdir(datadir):
            raise OSError(f"Data cache directory {datadir} is not a directory")

        return datadir
    except OSError as e:
        msg = "Remote data cache could not be accessed due to "
        estr = "" if len(e.args) < 1 else (": " + str(e))
        warn(CacheMissingWarning(msg + e.__class__.__name__ + estr))
        raise


def _url_to_dirname(url):
    if not _is_url(url):
        raise ValueError(f"Malformed URL: '{url}'")
    urlobj = list(urllib.parse.urlsplit(url))
    urlobj[1] = urlobj[1].lower()
    if urlobj[0].lower() in ["http", "https"] and urlobj[1] and urlobj[2] == "":
        urlobj[2] = "/"
    url_c = urllib.parse.urlunsplit(urlobj)
    return hashlib.md5(url_c.encode("utf-8")).hexdigest()


class ReadOnlyDict(dict):
    def __setitem__(self, key, value):
        raise TypeError("This object is read-only.")


_NOTHING = ReadOnlyDict({})


class CacheDamaged(ValueError):

    def __init__(self, *args, bad_urls=None, bad_files=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.bad_urls = bad_urls if bad_urls is not None else []
        self.bad_files = bad_files if bad_files is not None else []


def check_download_cache(pkgname="astropy"):
    bad_files = set()
    messages = set()
    dldir = _get_download_cache_loc(pkgname=pkgname)
    with os.scandir(dldir) as it:
        for entry in it:
            f = os.path.abspath(os.path.join(dldir, entry.name))
            if entry.name.startswith("rmtree-"):
                if f not in _tempfilestodel:
                    bad_files.add(f)
                    messages.add(f"Cache entry {entry.name} not scheduled for deletion")
            elif entry.is_dir():
                for sf in os.listdir(f):
                    if sf in ["url", "contents"]:
                        continue
                    sf = os.path.join(f, sf)
                    bad_files.add(sf)
                    messages.add(f"Unexpected file f{sf}")
                urlf = os.path.join(f, "url")
                url = None
                if not os.path.isfile(urlf):
                    bad_files.add(urlf)
                    messages.add(f"Problem with URL file f{urlf}")
                else:
                    url = get_file_contents(urlf, encoding="utf-8")
                    if not _is_url(url):
                        bad_files.add(f)
                        messages.add(f"Malformed URL: {url}")
                    else:
                        hashname = _url_to_dirname(url)
                        if entry.name != hashname:
                            bad_files.add(f)
                            messages.add(
                                f"URL hashes to {hashname} but is stored in"
                                f" {entry.name}"
                            )
                if not os.path.isfile(os.path.join(f, "contents")):
                    bad_files.add(f)
                    if url is None:
                        messages.add(f"Hash {entry.name} is missing contents")
                    else:
                        messages.add(
                            f"URL {url} with hash {entry.name} is missing contents"
                        )
            else:
                bad_files.add(f)
                messages.add(f"Left-over non-directory {f} in cache")
    if bad_files:
        raise CacheDamaged("\n".join(messages), bad_files=bad_files)


@contextlib.contextmanager
def _SafeTemporaryDirectory(suffix=None, prefix=None, dir=None):
    d = mkdtemp(suffix=suffix, prefix=prefix, dir=dir)
    try:
        yield d
    finally:
        try:
            shutil.rmtree(d)
        except OSError:
            pass


def _rmtree(path, replace=None):
    with TemporaryDirectory(
        prefix="rmtree-", dir=os.path.dirname(os.path.abspath(path))
    ) as d:
        try:
            os.rename(path, os.path.join(d, "to-zap"))
        except FileNotFoundError:
            pass
        except PermissionError:
            warn(
                CacheMissingWarning(
                    f"Unable to remove directory {path} because a file in it "
                    "is in use and you are on Windows",
                    path,
                )
            )
            raise
        except OSError as e:
            if e.errno == errno.EXDEV:
                warn(e.strerror, AstropyWarning)
                shutil.move(path, os.path.join(d, "to-zap"))
            else:
                raise

        if replace is not None:
            try:
                os.rename(replace, path)
            except FileExistsError:
                pass
            except OSError as e:
                if e.errno == errno.ENOTEMPTY:
                    pass
                elif e.errno == errno.EXDEV:
                    warn(e.strerror, AstropyWarning)
                    shutil.move(replace, path)
                else:
                    raise


def import_file_to_cache(
    url_key, filename, remove_original=False, pkgname="astropy", *, replace=True
):
    cache_dir = _get_download_cache_loc(pkgname=pkgname)
    cache_dirname = _url_to_dirname(url_key)
    local_dirname = os.path.join(cache_dir, cache_dirname)
    local_filename = os.path.join(local_dirname, "contents")
    with _SafeTemporaryDirectory(prefix="temp_dir", dir=cache_dir) as temp_dir:
        temp_filename = os.path.join(temp_dir, "contents")
        shutil.copy(filename, temp_filename)
        with open(os.path.join(temp_dir, "url"), "w", encoding="utf-8") as f:
            f.write(url_key)
        if replace:
            _rmtree(local_dirname, replace=temp_dir)
        else:
            try:
                os.rename(temp_dir, local_dirname)
            except FileExistsError:
                pass
            except OSError as e:
                if e.errno == errno.ENOTEMPTY:
                    pass
                else:
                    raise
    if remove_original:
        os.remove(filename)
    return os.path.abspath(local_filename)


def get_cached_urls(pkgname="astropy"):
    return sorted(cache_contents(pkgname=pkgname).keys())


def cache_contents(pkgname="astropy"):
    r = {}
    try:
        dldir = _get_download_cache_loc(pkgname=pkgname)
    except OSError:
        return _NOTHING
    with os.scandir(dldir) as it:
        for entry in it:
            if entry.is_dir:
                url = get_file_contents(
                    os.path.join(dldir, entry.name, "url"), encoding="utf-8"
                )
                r[url] = os.path.abspath(os.path.join(dldir, entry.name, "contents"))
    return ReadOnlyDict(r)


def export_download_cache(
    filename_or_obj, urls=None, overwrite=False, pkgname="astropy"
):
    if urls is None:
        urls = get_cached_urls(pkgname)
    with zipfile.ZipFile(filename_or_obj, "w" if overwrite else "x") as z:
        for u in urls:
            fn = download_file(u, cache=True, sources=[], pkgname=pkgname)
            z_fn = urllib.parse.quote(u, safe="")
            z.write(fn, z_fn)


def import_download_cache(
    filename_or_obj, urls=None, update_cache=False, pkgname="astropy"
):
    with zipfile.ZipFile(filename_or_obj, "r") as z, TemporaryDirectory() as d:
        for i, zf in enumerate(z.infolist()):
            url = urllib.parse.unquote(zf.filename)
            if urls is not None and url not in urls:
                continue
            if not update_cache and is_url_in_cache(url, pkgname=pkgname):
                continue
            f_temp_name = os.path.join(d, str(i))
            with z.open(zf) as f_zip, open(f_temp_name, "wb") as f_temp:
                block = f_zip.read(conf.download_block_size)
                while block:
                    f_temp.write(block)
                    block = f_zip.read(conf.download_block_size)
            import_file_to_cache(
                url, f_temp_name, remove_original=True, pkgname=pkgname
            )
