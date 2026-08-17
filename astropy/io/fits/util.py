
import gzip
import io
import itertools
import mmap
import operator
import os
import platform
import signal
import sys
import tempfile
import textwrap
import threading
import warnings
import weakref
from contextlib import contextmanager, suppress
from functools import wraps

import numpy as np
from packaging.version import Version

from astropy.utils import data
from astropy.utils.exceptions import AstropyUserWarning

path_like = (str, bytes, os.PathLike)

cmp = lambda a, b: (a > b) - (a < b)

all_integer_types = (int, np.integer)


class NotifierMixin:
    """
    Mixin class that provides services by which objects can register
    listeners to changes on that object.

    All methods provided by this class are underscored, since this is intended
    for internal use to communicate between classes in a generic way, and is
    not machinery that should be exposed to users of the classes involved.

    Use the ``_add_listener`` method to register a listener on an instance of
    the notifier.  This registers the listener with a weak reference, so if
    no other references to the listener exist it is automatically dropped from
    the list and does not need to be manually removed.

    Call the ``_notify`` method on the notifier to update all listeners
    upon changes.  ``_notify('change_type', *args, **kwargs)`` results
    in calling ``listener._update_change_type(*args, **kwargs)`` on all
    listeners subscribed to that notifier.

    If a particular listener does not have the appropriate update method
    it is ignored.

    Examples
    --------
    >>> class Widget(NotifierMixin):
    ...     state = 1
    ...     def __init__(self, name):
    ...         self.name = name
    ...     def update_state(self):
    ...         self.state += 1
    ...         self._notify('widget_state_changed', self)
    ...
    >>> class WidgetListener:
    ...     def _update_widget_state_changed(self, widget):
    ...         print('Widget {0} changed state to {1}'.format(
    ...             widget.name, widget.state))
    ...
    >>> widget = Widget('fred')
    >>> listener = WidgetListener()
    >>> widget._add_listener(listener)
    >>> widget.update_state()
    Widget fred changed state to 2
    """

    _listeners = None

    def _add_listener(self, listener):
        if self._listeners is None:
            self._listeners = weakref.WeakValueDictionary()

        self._listeners[id(listener)] = listener

    def _remove_listener(self, listener):
        if self._listeners is None:
            return

        with suppress(KeyError):
            del self._listeners[id(listener)]

    def _notify(self, notification, *args, **kwargs):
        if self._listeners is None:
            return

        method_name = f"_update_{notification}"
        for listener in self._listeners.valuerefs():
            listener = listener()
            if listener is None:
                continue

            if hasattr(listener, method_name):
                method = getattr(listener, method_name)
                if callable(method):
                    method(*args, **kwargs)

    def __getstate__(self):
        try:
            state = super().__getstate__()
        except AttributeError:
            state = self.__dict__.copy()

        state["_listeners"] = None
        return state


def first(iterable):
    """
    Returns the first item returned by iterating over an iterable object.

    Examples
    --------
    >>> a = [1, 2, 3]
    >>> first(a)
    1
    """
    return next(iter(iterable))


def itersubclasses(cls, _seen=None):
    """
    Generator over all subclasses of a given class, in depth first order.

    >>> class A: pass
    >>> class B(A): pass
    >>> class C(A): pass
    >>> class D(B,C): pass
    >>> class E(D): pass
    >>>
    >>> for cls in itersubclasses(A):
    ...     print(cls.__name__)
    B
    D
    E
    C
    >>> # get ALL classes currently defined
    >>> [cls.__name__ for cls in itersubclasses(object)]
    [...'tuple', ...'type', ...]

    From http://code.activestate.com/recipes/576949/
    """
    if _seen is None:
        _seen = set()
    try:
        subs = cls.__subclasses__()
    except TypeError:
        subs = cls.__subclasses__(cls)
    for sub in sorted(subs, key=operator.attrgetter("__name__")):
        if sub not in _seen:
            _seen.add(sub)
            yield sub
            for sub in itersubclasses(sub, _seen):
                yield sub


def ignore_sigint(func):

    @wraps(func)
    def wrapped(*args, **kwargs):
        curr_thread = threading.current_thread()
        single_thread = (
            threading.active_count() == 1 and curr_thread.name == "MainThread"
        )

        class SigintHandler:
            def __init__(self):
                self.sigint_received = False

            def __call__(self, signum, frame):
                warnings.warn(
                    f"KeyboardInterrupt ignored until {func.__name__} is complete!",
                    AstropyUserWarning,
                )
                self.sigint_received = True

        sigint_handler = SigintHandler()

        if single_thread:
            old_handler = signal.signal(signal.SIGINT, sigint_handler)

        try:
            func(*args, **kwargs)
        finally:
            if single_thread:
                if old_handler is not None:
                    signal.signal(signal.SIGINT, old_handler)
                else:
                    signal.signal(signal.SIGINT, signal.SIG_DFL)

                if sigint_handler.sigint_received:
                    raise KeyboardInterrupt

    return wrapped


if sys.version_info[:2] >= (3, 10):
    from itertools import pairwise
else:

    def pairwise(iterable):
        a, b = itertools.tee(iterable)
        for _ in b:
            break
        return zip(a, b)


def encode_ascii(s):
    if isinstance(s, str):
        return s.encode("ascii")
    elif isinstance(s, np.ndarray) and issubclass(s.dtype.type, np.str_):
        ns = np.char.encode(s, "ascii").view(type(s))
        if ns.dtype.itemsize != s.dtype.itemsize / 4:
            ns = ns.astype((np.bytes_, s.dtype.itemsize / 4))
        return ns
    elif isinstance(s, np.ndarray) and not issubclass(s.dtype.type, np.bytes_):
        raise TypeError("string operation on non-string array")
    return s


def decode_ascii(s):
    if isinstance(s, bytes):
        try:
            return s.decode("ascii")
        except UnicodeDecodeError:
            warnings.warn(
                "non-ASCII characters are present in the FITS "
                'file header and have been replaced by "?" characters',
                AstropyUserWarning,
            )
            s = s.decode("ascii", errors="replace")
            return s.replace("\ufffd", "?")
    elif isinstance(s, np.ndarray) and issubclass(s.dtype.type, np.bytes_):
        if s.size == 0:
            dt = s.dtype.str.replace("S", "U")
            ns = np.array([], dtype=dt).view(type(s))
        else:
            ns = np.char.decode(s, "ascii").view(type(s))
        if ns.dtype.itemsize / 4 != s.dtype.itemsize:
            ns = ns.astype((np.str_, s.dtype.itemsize))
        return ns
    elif isinstance(s, np.ndarray) and not issubclass(s.dtype.type, np.str_):
        raise TypeError("string operation on non-string array")
    return s


def isreadable(f):
    if hasattr(f, "readable"):
        return f.readable()

    if hasattr(f, "closed") and f.closed:
        raise ValueError("I/O operation on closed file")

    if not hasattr(f, "read"):
        return False

    if hasattr(f, "mode") and not any(c in f.mode for c in "r+"):
        return False

    return True


def iswritable(f):
    if hasattr(f, "writable"):
        return f.writable()

    if hasattr(f, "closed") and f.closed:
        raise ValueError("I/O operation on closed file")

    if not hasattr(f, "write"):
        return False

    if hasattr(f, "mode") and not any(c in f.mode for c in "wa+"):
        return False

    return True


def isfile(f):
    if isinstance(f, io.FileIO):
        return True
    elif hasattr(f, "buffer"):
        return isfile(f.buffer)
    elif hasattr(f, "raw"):
        return isfile(f.raw)
    return False


def fileobj_name(f):
    if isinstance(f, (str, bytes)):
        return f
    elif isinstance(f, gzip.GzipFile):
        return fileobj_name(f.fileobj)
    elif hasattr(f, "name"):
        return f.name
    elif hasattr(f, "filename"):
        return f.filename
    elif hasattr(f, "__class__"):
        return str(f.__class__)
    else:
        return str(type(f))


def fileobj_closed(f):
    if isinstance(f, path_like):
        return True

    if hasattr(f, "closed"):
        return f.closed
    elif hasattr(f, "fileobj") and hasattr(f.fileobj, "closed"):
        return f.fileobj.closed
    elif hasattr(f, "fp") and hasattr(f.fp, "closed"):
        return f.fp.closed
    else:
        return False


def fileobj_mode(f):

    if hasattr(f, "fileobj") and hasattr(f.fileobj, "mode"):
        fileobj = f.fileobj

    elif hasattr(f, "fileobj_mode"):
        return f.fileobj_mode

    elif hasattr(f, "fp") and hasattr(f.fp, "mode"):
        fileobj = f.fp

    elif hasattr(f, "mode"):
        fileobj = f

    else:
        return None

    return _fileobj_normalize_mode(fileobj)


def _fileobj_normalize_mode(f):
    mode = f.mode

    if isinstance(f, gzip.GzipFile):
        if mode == gzip.READ:
            return "rb"
        elif mode == gzip.WRITE:
            return "wb"
        else:
            return None

    if "+" in mode:
        mode = mode.replace("+", "")
        mode += "+"

    return mode


def fileobj_is_binary(f):
    if hasattr(f, "binary"):
        return f.binary

    if isinstance(f, io.TextIOBase):
        return False

    mode = fileobj_mode(f)
    if mode:
        return "b" in mode
    else:
        return True


def translate(s, table, deletechars):
    if deletechars:
        table = table.copy()
        for c in deletechars:
            table[ord(c)] = None
    return s.translate(table)


def fill(text, width, **kwargs):
    paragraphs = text.split("\n\n")

    def maybe_fill(t):
        if all(len(line) < width for line in t.splitlines()):
            return t
        else:
            return textwrap.fill(t, width, **kwargs)

    return "\n\n".join(maybe_fill(p) for p in paragraphs)


CHUNKED_FROMFILE = None


def _array_from_file(infile, dtype, count):
    if isfile(infile):
        global CHUNKED_FROMFILE
        if CHUNKED_FROMFILE is None:
            if sys.platform == "darwin" and Version(platform.mac_ver()[0]) < Version(
                "10.9"
            ):
                CHUNKED_FROMFILE = True
            else:
                CHUNKED_FROMFILE = False

        if CHUNKED_FROMFILE:
            chunk_size = int(1024**3 / dtype.itemsize)
            if count < chunk_size:
                return np.fromfile(infile, dtype=dtype, count=count)
            else:
                array = np.empty(count, dtype=dtype)
                for beg in range(0, count, chunk_size):
                    end = min(count, beg + chunk_size)
                    array[beg:end] = np.fromfile(infile, dtype=dtype, count=end - beg)
                return array
        else:
            return np.fromfile(infile, dtype=dtype, count=count)
    else:
        read_size = np.dtype(dtype).itemsize * count
        s = infile.read(read_size)
        array = np.ndarray(buffer=s, dtype=dtype, shape=(count,))
        array = array.copy()
        return array


_OSX_WRITE_LIMIT = (2**32) - 1
_WIN_WRITE_LIMIT = (2**31) - 1


def _array_to_file(arr, outfile):
    try:
        seekable = outfile.seekable()
    except AttributeError:
        seekable = False

    if isfile(outfile) and seekable:
        write = lambda a, f: a.tofile(f)
    else:
        write = _array_to_file_like


    if (
        sys.platform == "darwin"
        and arr.nbytes >= _OSX_WRITE_LIMIT + 1
        and arr.nbytes % 4096 == 0
    ):
        chunksize = _OSX_WRITE_LIMIT // arr.itemsize
    elif sys.platform.startswith("win"):
        chunksize = _WIN_WRITE_LIMIT // arr.itemsize
    else:
        return write(arr, outfile)

    idx = 0
    arr = arr.view(np.ndarray).flatten()
    while idx < arr.nbytes:
        write(arr[idx : idx + chunksize], outfile)
        idx += chunksize


def _array_to_file_like(arr, fileobj):
    if len(arr) == 0:
        return

    if arr.flags.contiguous:

        try:
            fileobj.write(arr.data)
        except TypeError:
            pass
        else:
            return

    if hasattr(np, "nditer"):
        for item in np.nditer(arr, order="C"):
            fileobj.write(item.tobytes())
    else:
        byteorder = arr.dtype.byteorder
        if (sys.byteorder == "little" and byteorder == ">") or (
            sys.byteorder == "big" and byteorder == "<"
        ):
            for item in arr.flat:
                fileobj.write(item.byteswap().tobytes())
        else:
            for item in arr.flat:
                fileobj.write(item.tobytes())


def _write_string(f, s):
    binmode = fileobj_is_binary(f)

    if binmode and isinstance(s, str):
        s = encode_ascii(s)
    elif not binmode and not isinstance(f, str):
        s = decode_ascii(s)

    f.write(s)


def _convert_array(array, dtype):
    if array.dtype == dtype:
        return array
    elif array.dtype.itemsize == dtype.itemsize and not (
        np.issubdtype(array.dtype, np.number) and np.issubdtype(dtype, np.number)
    ):
        return array.view(dtype)
    else:
        return array.astype(dtype)


def _pseudo_zero(dtype):
    if dtype.kind == "i" and dtype.itemsize == 1:
        return -128

    assert dtype.kind == "u"
    return 1 << (dtype.itemsize * 8 - 1)


def _is_pseudo_integer(dtype):
    return (dtype.kind == "u" and dtype.itemsize >= 2) or (
        dtype.kind == "i" and dtype.itemsize == 1
    )


def _is_int(val):
    return isinstance(val, all_integer_types)


def _str_to_num(val):
    try:
        num = int(val)
    except ValueError:
        num = float(val)
    return num


def _words_group(s, width):
    words = []
    slen = len(s)

    arr = np.frombuffer(s.encode("utf8") + b" ", dtype="S1")

    blank_loc = np.nonzero(arr == b" ")[0]
    offset = 0
    xoffset = 0

    while True:
        try:
            loc = np.nonzero(blank_loc >= width + offset)[0][0]
        except IndexError:
            loc = len(blank_loc)

        if loc > 0:
            offset = blank_loc[loc - 1] + 1
        else:
            offset = -1

        if offset <= xoffset:
            offset = min(xoffset + width, slen)

        words.append(s[xoffset:offset])
        if offset >= slen:
            break
        xoffset = offset

    return words


def _tmp_name(input):
    if input is not None:
        input = os.path.dirname(input)
    f, fn = tempfile.mkstemp(dir=input)
    os.close(f)
    return fn


def _get_array_mmap(array):
    if isinstance(array, mmap.mmap):
        return array

    base = array
    while hasattr(base, "base") and base.base is not None:
        if isinstance(base.base, mmap.mmap):
            return base.base
        base = base.base


@contextmanager
def _free_space_check(hdulist, dirname=None):
    try:
        yield
    except OSError as exc:
        error_message = ""
        if not isinstance(hdulist, list):
            hdulist = [hdulist]
        if dirname is None:
            dirname = os.path.dirname(hdulist._file.name)
        if os.path.isdir(dirname):
            free_space = data.get_free_space_in_dir(dirname)
            hdulist_size = sum(hdu.size for hdu in hdulist)
            if free_space < hdulist_size:
                error_message = (
                    "Not enough space on disk: requested {}, available {}. ".format(
                        hdulist_size, free_space
                    )
                )

        for hdu in hdulist:
            hdu._close()

        raise OSError(error_message + str(exc))


def _extract_number(value, default):
    try:
        return int(_str_to_num(value))
    except (TypeError, ValueError):
        return default


def get_testdata_filepath(filename):
    return data.get_pkg_data_filename(f"io/fits/tests/data/{filename}", "astropy")


def _rstrip_inplace(array):

    dt = array.dtype

    if dt.kind not in "SU":
        raise TypeError("This function can only be used on string arrays")
    bpc = 1 if dt.kind == "S" else 4
    dt_int = f"({dt.itemsize // bpc},){dt.byteorder}u{bpc}"
    b = array.view(dt_int, np.ndarray)
    bufsize = np.getbufsize()
    if b.ndim > 2:
        try:
            b.shape = -1, b.shape[-1]
        except AttributeError:
            pass
    for j in range(0, b.shape[0], bufsize):
        c = b[j : j + bufsize]
        mask = np.ones(c.shape[:-1], dtype=bool)
        for i in range(-1, -c.shape[-1], -1):
            mask &= c[..., i] == 32
            c[..., i][mask] = 0
            mask = c[..., i] == 0

    return array


def _is_dask_array(data):
    if not hasattr(data, "compute"):
        return False

    try:
        from dask.array import Array
    except ImportError:
        return False
    else:
        return isinstance(data, Array)
