
import gzip
import itertools
import os
import re
import shutil
import sys
import warnings

import numpy as np

from astropy.io.fits.file import FILE_MODES, _File
from astropy.io.fits.header import _pad_length
from astropy.io.fits.util import (
    _free_space_check,
    _get_array_mmap,
    _is_int,
    _tmp_name,
    fileobj_closed,
    fileobj_mode,
    ignore_sigint,
    isfile,
)
from astropy.io.fits.verify import VerifyError, VerifyWarning, _ErrList, _Verify
from astropy.utils import indent

from astropy.utils.compat.optional_deps import HAS_BZ2
from astropy.utils.exceptions import AstropyUserWarning

from . import compressed
from .base import ExtensionHDU, _BaseHDU, _NonstandardHDU, _ValidHDU
from .groups import GroupsHDU
from .image import ImageHDU, PrimaryHDU

if HAS_BZ2:
    import bz2

__all__ = ["HDUList", "fitsopen"]

FITS_SIGNATURE = b"SIMPLE  =                    T"


def fitsopen(
    name,
    mode="readonly",
    memmap=None,
    save_backup=False,
    cache=True,
    lazy_load_hdus=None,
    ignore_missing_simple=False,
    *,
    use_fsspec=None,
    fsspec_kwargs=None,
    **kwargs,
):
    from astropy.io.fits import conf

    if memmap is None:
        memmap = None if conf.use_memmap else False
    else:
        memmap = bool(memmap)

    if lazy_load_hdus is None:
        lazy_load_hdus = conf.lazy_load_hdus
    else:
        lazy_load_hdus = bool(lazy_load_hdus)

    if "uint" not in kwargs:
        kwargs["uint"] = conf.enable_uint

    if not name:
        raise ValueError(f"Empty filename: {name!r}")

    return HDUList.fromfile(
        name,
        mode,
        memmap,
        save_backup,
        cache,
        lazy_load_hdus,
        ignore_missing_simple,
        use_fsspec=use_fsspec,
        fsspec_kwargs=fsspec_kwargs,
        **kwargs,
    )


class HDUList(list, _Verify):

    def __init__(self, hdus=[], file=None):
        if isinstance(file, bytes):
            self._data = file
            self._file = None
        else:
            self._file = file
            self._data = None

        self._open_kwargs = {}
        self._in_read_next_hdu = False

        if file is None:
            self._read_all = True
        elif self._file is not None:
            self._read_all = self._file.mode == "ostream"
        else:
            self._read_all = False

        if hdus is None:
            hdus = []

        if isinstance(hdus, _ValidHDU):
            hdus = [hdus]
        elif not isinstance(hdus, (HDUList, list)):
            raise TypeError("Invalid input for HDUList.")

        for idx, hdu in enumerate(hdus):
            if not isinstance(hdu, _BaseHDU):
                raise TypeError(f"Element {idx} in the HDUList input is not an HDU.")

        super().__init__(hdus)

        if file is None:
            self.update_extend()

    def __len__(self):
        if not self._in_read_next_hdu:
            self.readall()

        return super().__len__()

    def __repr__(self):
        is_fsspec_file = self._file and "fsspec" in str(
            self._file._file.__class__.__bases__
        )
        if not self._read_all and is_fsspec_file:
            return f"{type(self)} (partially read)"

        self.readall()

        return super().__repr__()

    def __iter__(self):
        for idx in itertools.count():
            try:
                yield self[idx]
            except IndexError:
                break

    def __getitem__(self, key):
        if isinstance(key, slice):
            max_idx = key.stop
            if max_idx is None:
                max_idx = len(self)

            max_idx = self._positive_index_of(max_idx)

            number_loaded = super().__len__()

            if max_idx >= number_loaded:
                for i in range(number_loaded, max_idx):
                    if not self._read_next_hdu():
                        break

            try:
                hdus = super().__getitem__(key)
            except IndexError as e:
                if self._read_all:
                    raise e
                else:
                    raise IndexError(
                        "HDU not found, possibly because the index "
                        "is out of range, or because the file was "
                        "closed before all HDUs were read"
                    )
            else:
                return HDUList(hdus)

        try:
            return self._try_while_unread_hdus(
                super().__getitem__, self._positive_index_of(key)
            )
        except IndexError as e:
            if self._read_all:
                raise e
            else:
                raise IndexError(
                    "HDU not found, possibly because the index "
                    "is out of range, or because the file was "
                    "closed before all HDUs were read"
                )

    def __contains__(self, item):
        try:
            self._try_while_unread_hdus(self.index_of, item)
        except (KeyError, ValueError):
            return False

        return True

    def __setitem__(self, key, hdu):
        _key = self._positive_index_of(key)
        if isinstance(hdu, (slice, list)):
            if _is_int(_key):
                raise ValueError("An element in the HDUList must be an HDU.")
            for item in hdu:
                if not isinstance(item, _BaseHDU):
                    raise ValueError(f"{item} is not an HDU.")
        else:
            if not isinstance(hdu, _BaseHDU):
                raise ValueError(f"{hdu} is not an HDU.")

        try:
            self._try_while_unread_hdus(super().__setitem__, _key, hdu)
        except IndexError:
            raise IndexError(f"Extension {key} is out of bound or not found.")

        self._resize = True
        self._truncate = False

    def __delitem__(self, key):
        if isinstance(key, slice):
            end_index = len(self)
        else:
            key = self._positive_index_of(key)
            end_index = len(self) - 1

        self._try_while_unread_hdus(super().__delitem__, key)

        if key == end_index or key == -1 and not self._resize:
            self._truncate = True
        else:
            self._truncate = False
            self._resize = True

    def __enter__(self):
        return self

    def __exit__(self, type, value, traceback):
        output_verify = self._open_kwargs.get("output_verify", "exception")
        self.close(output_verify=output_verify)

    @classmethod
    def fromfile(
        cls,
        fileobj,
        mode=None,
        memmap=None,
        save_backup=False,
        cache=True,
        lazy_load_hdus=True,
        ignore_missing_simple=False,
        **kwargs,
    ):
        return cls._readfrom(
            fileobj=fileobj,
            mode=mode,
            memmap=memmap,
            save_backup=save_backup,
            cache=cache,
            ignore_missing_simple=ignore_missing_simple,
            lazy_load_hdus=lazy_load_hdus,
            **kwargs,
        )

    @classmethod
    def fromstring(cls, data, **kwargs):
        try:
            np.ndarray((), dtype="ubyte", buffer=data)
        except TypeError:
            raise TypeError(
                f"The provided object {data} does not contain an underlying "
                "memory buffer.  fromstring() requires an object that "
                "supports the buffer interface such as bytes, buffer, "
                "memoryview, ndarray, etc.  This restriction is to ensure "
                "that efficient access to the array/table data is possible."
            )

        return cls._readfrom(data=data, **kwargs)

    def fileinfo(self, index):
        if self._file is not None:
            output = self[index].fileinfo()

            if not output:
                f = None

                for hdu in self:
                    info = hdu.fileinfo()

                    if info:
                        f = info["file"]
                        fm = info["filemode"]
                        break

                output = {
                    "file": f,
                    "filemode": fm,
                    "hdrLoc": None,
                    "datLoc": None,
                    "datSpan": None,
                }

            output["filename"] = self._file.name
            output["resized"] = self._wasresized()
        else:
            output = None

        return output

    def __copy__(self):
        return self[:]

    copy = __copy__

    def __deepcopy__(self, memo=None):
        return HDUList([hdu.copy() for hdu in self])

    def pop(self, index=-1):
        self.readall()
        list_index = self.index_of(index)
        return super().pop(list_index)

    def insert(self, index, hdu):
        if not isinstance(hdu, _BaseHDU):
            raise ValueError(f"{hdu} is not an HDU.")

        num_hdus = len(self)

        if index == 0 or num_hdus == 0:
            if num_hdus != 0:
                if isinstance(self[0], GroupsHDU):
                    raise ValueError(
                        "The current Primary HDU is a GroupsHDU.  "
                        "It can't be made into an extension HDU, "
                        "so another HDU cannot be inserted before it."
                    )

                hdu1 = ImageHDU(self[0].data, self[0].header)

                super().insert(1, hdu1)
                super().__delitem__(0)

            if not isinstance(hdu, (PrimaryHDU, _NonstandardHDU)):
                if isinstance(hdu, ImageHDU):
                    hdu = PrimaryHDU(hdu.data, hdu.header)
                else:
                    phdu = PrimaryHDU()

                    super().insert(0, phdu)
                    index = 1
        else:
            if isinstance(hdu, GroupsHDU):
                raise ValueError("A GroupsHDU must be inserted as a Primary HDU.")

            if isinstance(hdu, PrimaryHDU):
                hdu = ImageHDU(hdu.data, hdu.header)

        super().insert(index, hdu)
        hdu._new = True
        self._resize = True
        self._truncate = False
        self.update_extend()

    def append(self, hdu):
        if not isinstance(hdu, _BaseHDU):
            raise ValueError("HDUList can only append an HDU.")

        if len(self) > 0:
            if isinstance(hdu, GroupsHDU):
                raise ValueError("Can't append a GroupsHDU to a non-empty HDUList")

            if isinstance(hdu, PrimaryHDU):
                hdu = ImageHDU(hdu.data, hdu.header)
        else:
            if not isinstance(hdu, (PrimaryHDU, _NonstandardHDU)):
                if isinstance(hdu, ImageHDU):
                    hdu = PrimaryHDU(hdu.data, hdu.header)
                else:
                    phdu = PrimaryHDU()
                    super().append(phdu)

        super().append(hdu)
        hdu._new = True
        self._resize = True
        self._truncate = False

        self.update_extend()

    def index_of(self, key):
        if _is_int(key):
            return key
        elif isinstance(key, tuple):
            _key, _ver = key
        elif isinstance(key, _BaseHDU):
            return self.index(key)
        else:
            _key = key
            _ver = None

        if not isinstance(_key, str):
            raise KeyError(
                "{} indices must be integers, extension names as strings, "
                "or (extname, version) tuples; got {}"
                "".format(self.__class__.__name__, _key)
            )

        _key = (_key.strip()).upper()

        found = None
        for idx, hdu in enumerate(self):
            name = hdu.name
            if isinstance(name, str):
                name = name.strip().upper()
            if (name == _key or (_key == "PRIMARY" and idx == 0)) and (
                _ver is None or _ver == hdu.ver
            ):
                found = idx
                break

        if found is None:
            raise KeyError(f"Extension {key!r} not found.")
        else:
            return found

    def _positive_index_of(self, key):
        index = self.index_of(key)

        if index >= 0:
            return index

        if abs(index) > len(self):
            raise IndexError(f"Extension {index} is out of bound or not found.")

        return len(self) + index

    def readall(self):
        while self._read_next_hdu():
            pass

    @ignore_sigint
    def flush(self, output_verify="fix", verbose=False):
        if self._file.mode not in ("append", "update", "ostream"):
            warnings.warn(
                f"Flush for '{self._file.mode}' mode is not supported.",
                AstropyUserWarning,
            )
            return

        save_backup = self._open_kwargs.get("save_backup", False)
        if save_backup and self._file.mode in ("append", "update"):
            filename = self._file.name
            if os.path.exists(filename):
                backup = filename + ".bak"
                idx = 1
                while os.path.exists(backup):
                    backup = filename + ".bak." + str(idx)
                    idx += 1
                warnings.warn(
                    f"Saving a backup of {filename} to {backup}.", AstropyUserWarning
                )
                try:
                    shutil.copy(filename, backup)
                except OSError as exc:
                    raise OSError(
                        f"Failed to save backup to destination {filename}"
                    ) from exc

        self.verify(option=output_verify)

        if self._file.mode in ("append", "ostream"):
            for hdu in self:
                if verbose:
                    try:
                        extver = str(hdu._header["extver"])
                    except KeyError:
                        extver = ""

                if hdu._new:
                    hdu._prewriteto(checksum=hdu._output_checksum)
                    with _free_space_check(self):
                        hdu._writeto(self._file)
                        if verbose:
                            print("append HDU", hdu.name, extver)
                        hdu._new = False
                    hdu._postwriteto()

        elif self._file.mode == "update":
            self._flush_update()

    def update_extend(self):
        if not len(self):
            return

        if not isinstance(self[0], PrimaryHDU):
            return

        hdr = self[0].header

        def get_first_ext():
            try:
                return self[1]
            except IndexError:
                return None

        if "EXTEND" in hdr:
            if not hdr["EXTEND"] and get_first_ext() is not None:
                hdr["EXTEND"] = True
        elif get_first_ext() is not None:
            if hdr["NAXIS"] == 0:
                hdr.set("EXTEND", True, after="NAXIS")
            else:
                n = hdr["NAXIS"]
                hdr.set("EXTEND", True, after="NAXIS" + str(n))

    def writeto(
        self, fileobj, output_verify="exception", overwrite=False, checksum=False
    ):
        if len(self) == 0:
            warnings.warn("There is nothing to write.", AstropyUserWarning)
            return

        self.verify(option=output_verify)

        self.update_extend()

        closed = isinstance(fileobj, str) or fileobj_closed(fileobj)

        mode = FILE_MODES[fileobj_mode(fileobj)] if isfile(fileobj) else "ostream"

        fileobj = _File(fileobj, mode=mode, overwrite=overwrite)
        hdulist = self.fromfile(fileobj)
        try:
            dirname = os.path.dirname(hdulist._file.name)
        except (AttributeError, TypeError):
            dirname = None

        try:
            with _free_space_check(self, dirname=dirname):
                for hdu in self:
                    hdu._prewriteto(checksum=checksum)
                    hdu._writeto(hdulist._file)
                    hdu._postwriteto()
        finally:
            hdulist.close(output_verify=output_verify, closed=closed)

    def close(self, output_verify="exception", verbose=False, closed=True):
        try:
            if (
                self._file
                and self._file.mode in ("append", "update")
                and not self._file.closed
            ):
                self.flush(output_verify=output_verify, verbose=verbose)
        finally:
            if self._file and closed and hasattr(self._file, "close"):
                self._file.close()

            for hdu in self:
                hdu._close(closed=closed)

    def info(self, output=None):
        if output is None:
            output = sys.stdout

        if self._file is None:
            name = "(No file associated with this HDUList)"
        else:
            name = self._file.name

        results = [
            f"Filename: {name}",
            "No.    Name      Ver    Type      Cards   Dimensions   Format",
        ]

        format = "{:3d}  {:10}  {:3} {:11}  {:5d}   {}   {}   {}"
        default = ("", "", "", 0, (), "", "")
        for idx, hdu in enumerate(self):
            summary = hdu._summary()
            if len(summary) < len(default):
                summary += default[len(summary) :]
            summary = (idx,) + summary
            if output:
                results.append(format.format(*summary))
            else:
                results.append(summary)

        if output:
            output.write("\n".join(results))
            output.write("\n")
            output.flush()
        else:
            return results[2:]

    def filename(self):
        if self._file is not None:
            if hasattr(self._file, "name"):
                return self._file.name
        return None

    @classmethod
    def _readfrom(
        cls,
        fileobj=None,
        data=None,
        mode=None,
        memmap=None,
        cache=True,
        lazy_load_hdus=True,
        ignore_missing_simple=False,
        *,
        use_fsspec=None,
        fsspec_kwargs=None,
        **kwargs,
    ):
        if fileobj is not None:
            if not isinstance(fileobj, _File):
                fileobj = _File(
                    fileobj,
                    mode=mode,
                    memmap=memmap,
                    cache=cache,
                    use_fsspec=use_fsspec,
                    fsspec_kwargs=fsspec_kwargs,
                )
            mode = fileobj.mode
            hdulist = cls(file=fileobj)
        else:
            if mode is None:
                mode = "readonly"

            hdulist = cls(file=data)

        if (
            not ignore_missing_simple
            and hdulist._file
            and hdulist._file.mode != "ostream"
            and hdulist._file.size > 0
        ):
            pos = hdulist._file.tell()
            simple = hdulist._file.read(80)
            match_sig = simple[:29] == FITS_SIGNATURE[:-1] and simple[29:30] in (
                b"T",
                b"F",
            )

            if not match_sig:
                match_sig_relaxed = re.match(rb"SIMPLE\s*=\s*[T|F]", simple)

                if match_sig_relaxed:
                    warnings.warn(
                        "Found a SIMPLE card but its format doesn't"
                        " respect the FITS Standard",
                        VerifyWarning,
                    )
                else:
                    if hdulist._file.close_on_error:
                        hdulist._file.close()
                    raise OSError(
                        "No SIMPLE card found, this file does not appear to "
                        "be a valid FITS file. If this is really a FITS file, "
                        "try with ignore_missing_simple=True"
                    )

            hdulist._file.seek(pos)

        hdulist._open_kwargs = kwargs

        if fileobj is not None and fileobj.writeonly:
            return hdulist

        read_one = hdulist._read_next_hdu()

        if not read_one and mode in ("readonly", "denywrite"):
            if hdulist._file.close_on_error:
                hdulist._file.close()

            raise OSError("Empty or corrupt FITS file")

        if not lazy_load_hdus or kwargs.get("checksum") is True:
            while hdulist._read_next_hdu():
                pass

        hdulist._resize = False
        hdulist._truncate = False

        return hdulist

    def _try_while_unread_hdus(self, func, *args, **kwargs):
        while True:
            try:
                return func(*args, **kwargs)
            except Exception:
                if self._read_next_hdu():
                    continue
                else:
                    raise

    def _read_next_hdu(self):
        if self._read_all:
            return False

        saved_compression_enabled = compressed.COMPRESSION_ENABLED
        fileobj, data, kwargs = self._file, self._data, self._open_kwargs

        if fileobj is not None and fileobj.closed:
            return False

        try:
            self._in_read_next_hdu = True

            if (
                "disable_image_compression" in kwargs
                and kwargs["disable_image_compression"]
            ):
                compressed.COMPRESSION_ENABLED = False

            try:
                if fileobj is not None:
                    try:
                        if len(self) > 0:
                            last = self[len(self) - 1]
                            if last._data_offset is not None:
                                offset = last._data_offset + last._data_size
                                fileobj.seek(offset, os.SEEK_SET)

                        hdu = _BaseHDU.readfrom(fileobj, **kwargs)
                    except EOFError:
                        self._read_all = True
                        return False
                    except OSError:
                        if self._file.close_on_error:
                            self._file.close()

                        if fileobj.writeonly:
                            self._read_all = True
                            return False
                        else:
                            raise
                else:
                    if not data:
                        self._read_all = True
                        return False
                    hdu = _BaseHDU.fromstring(data, **kwargs)
                    self._data = data[hdu._data_offset + hdu._data_size :]

                super().append(hdu)
                if len(self) == 1:
                    self.update_extend()

                hdu._new = False
                if "checksum" in kwargs:
                    hdu._output_checksum = kwargs["checksum"]
            except (VerifyError, ValueError) as exc:
                warnings.warn(
                    "Error validating header for HDU #{} (note: Astropy "
                    "uses zero-based indexing).\n{}\n"
                    "There may be extra bytes after the last HDU or the "
                    "file is corrupted.".format(len(self), indent(str(exc))),
                    VerifyWarning,
                )
                del exc
                self._read_all = True
                return False
        finally:
            compressed.COMPRESSION_ENABLED = saved_compression_enabled
            self._in_read_next_hdu = False

        return True

    def _verify(self, option="warn"):
        errs = _ErrList([], unit="HDU")

        if (
            len(self) > 0
            and (not isinstance(self[0], PrimaryHDU))
            and (not isinstance(self[0], _NonstandardHDU))
        ):
            err_text = "HDUList's 0th element is not a primary HDU."
            fix_text = "Fixed by inserting one as 0th HDU."

            def fix(self=self):
                self.insert(0, PrimaryHDU())

            err = self.run_option(option, err_text=err_text, fix_text=fix_text, fix=fix)
            errs.append(err)

        if len(self) > 1 and (
            "EXTEND" not in self[0].header or self[0].header["EXTEND"] is not True
        ):
            err_text = (
                "Primary HDU does not contain an EXTEND keyword "
                "equal to T even though there are extension HDUs."
            )
            fix_text = "Fixed by inserting or updating the EXTEND keyword."

            def fix(header=self[0].header):
                naxis = header["NAXIS"]
                if naxis == 0:
                    after = "NAXIS"
                else:
                    after = "NAXIS" + str(naxis)
                header.set("EXTEND", value=True, after=after)

            errs.append(
                self.run_option(option, err_text=err_text, fix_text=fix_text, fix=fix)
            )

        for idx, hdu in enumerate(self):
            if idx > 0 and (not isinstance(hdu, ExtensionHDU)):
                err_text = f"HDUList's element {str(idx)} is not an extension HDU."

                err = self.run_option(option, err_text=err_text, fixable=False)
                errs.append(err)

            else:
                result = hdu._verify(option)
                if result:
                    errs.append(result)
        return errs

    def _flush_update(self):
        for hdu in self:
            hdu._prewriteto(checksum=hdu._output_checksum, inplace=True)

        try:
            self._wasresized()

            if self._resize or self._file.compression:
                self._flush_resize()
            else:
                for hdu in self:
                    hdu._writeto(self._file, inplace=True)

            for hdu in self:
                hdu._header._modified = False
        finally:
            for hdu in self:
                hdu._postwriteto()

    def _flush_resize(self):
        old_name = self._file.name
        old_memmap = self._file.memmap
        name = _tmp_name(old_name)

        if not self._file.file_like:
            old_mode = os.stat(old_name).st_mode
            if self._file.compression == "gzip":
                new_file = gzip.GzipFile(name, mode="ab+")
            elif self._file.compression == "bzip2":
                if not HAS_BZ2:
                    raise ModuleNotFoundError(
                        "This Python installation does not provide the bz2 module."
                    )
                new_file = bz2.BZ2File(name, mode="w")
            else:
                new_file = name

            with self.fromfile(new_file, mode="append") as hdulist:
                for hdu in self:
                    hdu._writeto(hdulist._file, inplace=True, copy=True)
                if sys.platform.startswith("win"):
                    mmaps = [
                        (idx, _get_array_mmap(hdu.data), hdu.data)
                        for idx, hdu in enumerate(self)
                        if hdu._has_data
                    ]

                hdulist._file.close()
                self._file.close()
            if sys.platform.startswith("win"):
                for idx, mmap, arr in mmaps:
                    if mmap is not None:
                        mmap.close()

            os.remove(self._file.name)

            os.rename(name, old_name)
            os.chmod(old_name, old_mode)

            if isinstance(new_file, gzip.GzipFile):
                old_file = gzip.GzipFile(old_name, mode="rb+")
            else:
                old_file = old_name

            ffo = _File(old_file, mode="update", memmap=old_memmap)

            self._file = ffo

            for hdu in self:
                if hdu._has_data and _get_array_mmap(hdu.data) is not None:
                    del hdu.data
                hdu._file = ffo

            if sys.platform.startswith("win"):
                for idx, mmap, arr in mmaps:
                    if mmap is not None:
                        with warnings.catch_warnings():
                            warnings.simplefilter("ignore", category=DeprecationWarning)
                            arr.data = self[idx].data.data
                del mmaps

        else:
            self.writeto(name)
            hdulist = self.fromfile(name)
            ffo = self._file

            ffo.truncate(0)
            ffo.seek(0)

            for hdu in hdulist:
                hdu._writeto(ffo, inplace=True, copy=True)

            hdulist.close()
            os.remove(hdulist._file.name)

        self._resize = False
        self._truncate = False
        for hdu in self:
            hdu._header._modified = False
            hdu._new = False
            hdu._file = ffo

    def _wasresized(self, verbose=False):
        if not self._resize:
            for hdu in self:
                nbytes = len(str(hdu._header))
                if nbytes != (hdu._data_offset - hdu._header_offset):
                    self._resize = True
                    self._truncate = False
                    if verbose:
                        print("One or more header is resized.")
                    break

                if not hdu._has_data:
                    continue

                nbytes = hdu.size
                nbytes = nbytes + _pad_length(nbytes)
                if nbytes != hdu._data_size:
                    self._resize = True
                    self._truncate = False
                    if verbose:
                        print("One or more data area is resized.")
                    break

            if self._truncate:
                try:
                    self._file.truncate(hdu._data_offset + hdu._data_size)
                except OSError:
                    self._resize = True
                self._truncate = False

        return self._resize
