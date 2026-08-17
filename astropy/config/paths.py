
import os
import shutil
import sys
from functools import wraps

__all__ = ["get_config_dir", "get_cache_dir", "set_temp_config", "set_temp_cache"]


def _find_home():
    try:
        homedir = os.path.expanduser("~")
    except Exception:
        if os.name == "posix":
            if "HOME" in os.environ:
                homedir = os.environ["HOME"]
            else:
                raise OSError(
                    "Could not find unix home directory to search for "
                    "astropy config dir"
                )
        elif os.name == "nt":
            if "MSYSTEM" in os.environ and os.environ.get("HOME"):
                homedir = os.environ["HOME"]
            elif "HOMEDRIVE" in os.environ and "HOMEPATH" in os.environ:
                homedir = os.path.join(os.environ["HOMEDRIVE"], os.environ["HOMEPATH"])
            elif "USERPROFILE" in os.environ:
                homedir = os.path.join(os.environ["USERPROFILE"])
            else:
                try:
                    import winreg as wreg

                    shell_folders = r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders"
                    key = wreg.OpenKey(wreg.HKEY_CURRENT_USER, shell_folders)

                    homedir = wreg.QueryValueEx(key, "Personal")[0]
                    key.Close()
                except Exception:
                    if "HOME" in os.environ:
                        homedir = os.environ["HOME"]
                    else:
                        raise OSError(
                            "Could not find windows home directory to "
                            "search for astropy config dir"
                        )
        else:
            if "HOME" in os.environ:
                homedir = os.environ["HOME"]
            else:
                raise OSError(
                    "Could not find a home directory to search for "
                    "astropy config dir - are you on an unsupported "
                    "platform?"
                )
    return homedir


def get_config_dir(rootname="astropy"):
    linkto = None

    if set_temp_config._temp_path is not None:
        xch = set_temp_config._temp_path
        config_path = os.path.join(xch, rootname)
        if not os.path.exists(config_path):
            os.mkdir(config_path)
        return os.path.abspath(config_path)

    xch = os.environ.get("XDG_CONFIG_HOME")

    if xch is not None and os.path.exists(xch):
        xchpth = os.path.join(xch, rootname)
        if not os.path.islink(xchpth):
            if os.path.exists(xchpth):
                return os.path.abspath(xchpth)
            else:
                linkto = xchpth
    return os.path.abspath(_find_or_create_root_dir("config", linkto, rootname))


def get_cache_dir(rootname="astropy"):
    linkto = None

    if set_temp_cache._temp_path is not None:
        xch = set_temp_cache._temp_path
        cache_path = os.path.join(xch, rootname)
        if not os.path.exists(cache_path):
            os.mkdir(cache_path)
        return os.path.abspath(cache_path)

    xch = os.environ.get("XDG_CACHE_HOME")

    if xch is not None and os.path.exists(xch):
        xchpth = os.path.join(xch, rootname)
        if not os.path.islink(xchpth):
            if os.path.exists(xchpth):
                return os.path.abspath(xchpth)
            else:
                linkto = xchpth

    return os.path.abspath(_find_or_create_root_dir("cache", linkto, rootname))


class _SetTempPath:
    _temp_path = None
    _default_path_getter = None

    def __init__(self, path=None, delete=False):
        if path is not None:
            path = os.path.abspath(path)

        self._path = path
        self._delete = delete
        self._prev_path = self.__class__._temp_path

    def __enter__(self):
        self.__class__._temp_path = self._path
        try:
            return self._default_path_getter("astropy")
        except Exception:
            self.__class__._temp_path = self._prev_path
            raise

    def __exit__(self, *args):
        self.__class__._temp_path = self._prev_path

        if self._delete and self._path is not None:
            shutil.rmtree(self._path)

    def __call__(self, func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            with self:
                func(*args, **kwargs)

        return wrapper


class set_temp_config(_SetTempPath):

    _default_path_getter = staticmethod(get_config_dir)

    def __enter__(self):
        from .configuration import _cfgobjs

        self._cfgobjs_copy = _cfgobjs.copy()
        _cfgobjs.clear()
        return super().__enter__()

    def __exit__(self, *args):
        from .configuration import _cfgobjs

        _cfgobjs.clear()
        _cfgobjs.update(self._cfgobjs_copy)
        del self._cfgobjs_copy
        super().__exit__(*args)


class set_temp_cache(_SetTempPath):

    _default_path_getter = staticmethod(get_cache_dir)


def _find_or_create_root_dir(dirnm, linkto, pkgname="astropy"):
    innerdir = os.path.join(_find_home(), f".{pkgname}")
    maindir = os.path.join(_find_home(), f".{pkgname}", dirnm)

    if not os.path.exists(maindir):
        if not os.path.exists(innerdir):
            try:
                os.mkdir(innerdir)
            except OSError:
                if not os.path.isdir(innerdir):
                    raise
        elif not os.path.isdir(innerdir):
            raise OSError(
                f"Intended {pkgname} {dirnm} directory {maindir} is actually a file."
            )

        try:
            os.mkdir(maindir)
        except OSError:
            if not os.path.isdir(maindir):
                raise

        if (
            not sys.platform.startswith("win")
            and linkto is not None
            and not os.path.exists(linkto)
        ):
            os.symlink(maindir, linkto)

    elif not os.path.isdir(maindir):
        raise OSError(
            f"Intended {pkgname} {dirnm} directory {maindir} is actually a file."
        )

    return os.path.abspath(maindir)
