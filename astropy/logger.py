
import inspect
import logging
import os
import sys
import warnings
from contextlib import contextmanager

from . import conf as _conf
from . import config as _config
from .utils import find_current_module
from .utils.exceptions import AstropyUserWarning, AstropyWarning

__all__ = ["Conf", "conf", "log", "AstropyLogger", "LoggingError"]

logging_levels = [
    "NOTSET",
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL",
    "FATAL",
]
for level in logging_levels:
    globals()[level] = getattr(logging, level)
__all__ += logging_levels


log = None


class LoggingError(Exception):
    pass


class _AstLogIPYExc(Exception):
    pass


class Conf(_config.ConfigNamespace):

    log_level = _config.ConfigItem(
        "INFO",
        "Threshold for the logging messages. Logging "
        "messages that are less severe than this level "
        "will be ignored. The levels are ``'DEBUG'``, "
        "``'INFO'``, ``'WARNING'``, ``'ERROR'``.",
    )
    log_warnings = _config.ConfigItem(True, "Whether to log `warnings.warn` calls.")
    log_exceptions = _config.ConfigItem(
        False, "Whether to log exceptions before raising them."
    )
    log_to_file = _config.ConfigItem(
        False, "Whether to always log messages to a log file."
    )
    log_file_path = _config.ConfigItem(
        "",
        "The file to log messages to.  If empty string is given, "
        "it defaults to a file ``'astropy.log'`` in "
        "the astropy config directory.",
    )
    log_file_level = _config.ConfigItem(
        "INFO", "Threshold for logging messages to `log_file_path`."
    )
    log_file_format = _config.ConfigItem(
        "%(asctime)r, %(origin)r, %(levelname)r, %(message)r",
        "Format for log file entries.",
    )
    log_file_encoding = _config.ConfigItem(
        "",
        "The encoding (e.g., UTF-8) to use for the log file.  If empty string "
        "is given, it defaults to the platform-preferred encoding.",
    )


conf = Conf()


def _init_log():
    global log

    orig_logger_cls = logging.getLoggerClass()
    logging.setLoggerClass(AstropyLogger)
    try:
        log = logging.getLogger("astropy")
        log._set_defaults()
    finally:
        logging.setLoggerClass(orig_logger_cls)

    return log


def _teardown_log():
    global log

    if log.exception_logging_enabled():
        log.disable_exception_logging()

    if log.warnings_logging_enabled():
        log.disable_warnings_logging()

    del log

    try:
        logging._acquireLock()
        try:
            loggerDict = logging.Logger.manager.loggerDict
            for key in loggerDict.keys():
                if key == "astropy" or key.startswith("astropy."):
                    del loggerDict[key]
        finally:
            logging._releaseLock()
    except Exception:
        pass


Logger = logging.getLoggerClass()


class AstropyLogger(Logger):

    def makeRecord(
        self,
        name,
        level,
        pathname,
        lineno,
        msg,
        args,
        exc_info,
        func=None,
        extra=None,
        sinfo=None,
    ):
        if extra is None:
            extra = {}
        if "origin" not in extra:
            current_module = find_current_module(1, finddiff=[True, "logging"])
            if current_module is not None:
                extra["origin"] = current_module.__name__
            else:
                extra["origin"] = "unknown"
        return Logger.makeRecord(
            self,
            name,
            level,
            pathname,
            lineno,
            msg,
            args,
            exc_info,
            func=func,
            extra=extra,
            sinfo=sinfo,
        )

    _showwarning_orig = None

    def _showwarning(self, *args, **kwargs):
        if not isinstance(args[0], AstropyWarning):
            return self._showwarning_orig(*args, **kwargs)

        warning = args[0]
        if type(warning) not in (AstropyWarning, AstropyUserWarning):
            message = f"{warning.__class__.__name__}: {args[0]}"
        else:
            message = str(args[0])

        mod_path = args[2]
        mod_name = None
        mod_path, ext = os.path.splitext(mod_path)
        for name, mod in list(sys.modules.items()):
            try:
                path = os.path.splitext(getattr(mod, "__file__", ""))[0]
            except Exception:
                continue
            if path == mod_path:
                mod_name = mod.__name__
                break

        if mod_name is not None:
            self.warning(message, extra={"origin": mod_name})
        else:
            self.warning(message)

    def warnings_logging_enabled(self):
        return self._showwarning_orig is not None

    def enable_warnings_logging(self):
        if self.warnings_logging_enabled():
            raise LoggingError("Warnings logging has already been enabled")
        self._showwarning_orig = warnings.showwarning
        warnings.showwarning = self._showwarning

    def disable_warnings_logging(self):
        if not self.warnings_logging_enabled():
            raise LoggingError("Warnings logging has not been enabled")
        if warnings.showwarning != self._showwarning:
            raise LoggingError(
                "Cannot disable warnings logging: "
                "warnings.showwarning was not set by this "
                "logger, or has been overridden"
            )
        warnings.showwarning = self._showwarning_orig
        self._showwarning_orig = None

    _excepthook_orig = None

    def _excepthook(self, etype, value, traceback):
        if traceback is None:
            mod = None
        else:
            tb = traceback
            while tb.tb_next is not None:
                tb = tb.tb_next
            mod = inspect.getmodule(tb)

        if len(value.args) > 0:
            message = f"{etype.__name__}: {str(value)}"
        else:
            message = str(etype.__name__)

        if mod is not None:
            self.error(message, extra={"origin": mod.__name__})
        else:
            self.error(message)
        self._excepthook_orig(etype, value, traceback)

    def exception_logging_enabled(self):
        try:
            ip = get_ipython()
        except NameError:
            ip = None

        if ip is None:
            return self._excepthook_orig is not None
        else:
            return _AstLogIPYExc in ip.custom_exceptions

    def enable_exception_logging(self):
        try:
            ip = get_ipython()
        except NameError:
            ip = None

        if self.exception_logging_enabled():
            raise LoggingError("Exception logging has already been enabled")

        if ip is None:
            self._excepthook_orig = sys.excepthook
            sys.excepthook = self._excepthook
        else:

            def ipy_exc_handler(ipyshell, etype, evalue, tb, tb_offset=None):
                self._excepthook(etype, evalue, tb)

                ipyshell.showtraceback((etype, evalue, tb), tb_offset=tb_offset)

            ip.set_custom_exc((BaseException, _AstLogIPYExc), ipy_exc_handler)

            self._excepthook_orig = lambda etype, evalue, tb: None

    def disable_exception_logging(self):
        try:
            ip = get_ipython()
        except NameError:
            ip = None

        if not self.exception_logging_enabled():
            raise LoggingError("Exception logging has not been enabled")

        if ip is None:
            if sys.excepthook != self._excepthook:
                raise LoggingError(
                    "Cannot disable exception logging: "
                    "sys.excepthook was not set by this logger, "
                    "or has been overridden"
                )
            sys.excepthook = self._excepthook_orig
            self._excepthook_orig = None
        else:
            ip.set_custom_exc(tuple(), None)

    def enable_color(self):
        _conf.use_color = True

    def disable_color(self):
        _conf.use_color = False

    @contextmanager
    def log_to_file(self, filename, filter_level=None, filter_origin=None):
        encoding = conf.log_file_encoding if conf.log_file_encoding else None
        fh = logging.FileHandler(filename, encoding=encoding)
        if filter_level is not None:
            fh.setLevel(filter_level)
        if filter_origin is not None:
            fh.addFilter(FilterOrigin(filter_origin))
        f = logging.Formatter(conf.log_file_format)
        fh.setFormatter(f)
        self.addHandler(fh)
        yield
        fh.close()
        self.removeHandler(fh)

    @contextmanager
    def log_to_list(self, filter_level=None, filter_origin=None):
        lh = ListHandler()
        if filter_level is not None:
            lh.setLevel(filter_level)
        if filter_origin is not None:
            lh.addFilter(FilterOrigin(filter_origin))
        self.addHandler(lh)
        yield lh.log_list
        self.removeHandler(lh)

    def _set_defaults(self):
        if self.warnings_logging_enabled():
            self.disable_warnings_logging()
        if self.exception_logging_enabled():
            self.disable_exception_logging()

        for handler in self.handlers[:]:
            self.removeHandler(handler)

        self.setLevel(conf.log_level)

        sh = StreamHandler()
        self.addHandler(sh)

        if conf.log_to_file:
            log_file_path = conf.log_file_path

            try:
                _ASTROPY_TEST_
                testing_mode = True
            except NameError:
                testing_mode = False

            try:
                if log_file_path == "" or testing_mode:
                    log_file_path = os.path.join(
                        _config.get_config_dir("astropy"), "astropy.log"
                    )
                else:
                    log_file_path = os.path.expanduser(log_file_path)

                encoding = conf.log_file_encoding if conf.log_file_encoding else None
                fh = logging.FileHandler(log_file_path, encoding=encoding)
            except OSError as e:
                warnings.warn(
                    f"log file {log_file_path!r} could not be opened for writing:"
                    f" {str(e)}",
                    RuntimeWarning,
                )
            else:
                formatter = logging.Formatter(conf.log_file_format)
                fh.setFormatter(formatter)
                fh.setLevel(conf.log_file_level)
                self.addHandler(fh)

        if conf.log_warnings:
            self.enable_warnings_logging()

        if conf.log_exceptions:
            self.enable_exception_logging()


class StreamHandler(logging.StreamHandler):

    def emit(self, record):
        if record.levelno <= logging.INFO:
            stream = sys.stdout
        else:
            stream = sys.stderr

        if record.levelno < logging.DEBUG or not _conf.use_color:
            print(record.levelname, end="", file=stream)
        else:
            from .utils.console import color_print

            if record.levelno < logging.INFO:
                color_print(record.levelname, "magenta", end="", file=stream)
            elif record.levelno < logging.WARN:
                color_print(record.levelname, "green", end="", file=stream)
            elif record.levelno < logging.ERROR:
                color_print(record.levelname, "brown", end="", file=stream)
            else:
                color_print(record.levelname, "red", end="", file=stream)
        record.message = f"{record.msg} [{record.origin:s}]"
        print(": " + record.message, file=stream)


class FilterOrigin:

    def __init__(self, origin):
        self.origin = origin

    def filter(self, record):
        return record.origin.startswith(self.origin)


class ListHandler(logging.Handler):

    def __init__(self, filter_level=None, filter_origin=None):
        logging.Handler.__init__(self)
        self.log_list = []

    def emit(self, record):
        self.log_list.append(record)
