---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
This module defines a logging class based on the built-in logging module.

.. note::

    This module is meant for internal ``astropy`` usage. For use in other
    packages, we recommend implementing your own logger instead.



## logging_levels {lead}
import the logging levels from logging so that one can do:
log.setLevel(log.DEBUG), for example

## log {lead}
Initialize by calling _init_log()

## LoggingError {doc}

    This exception is for various errors that occur in the astropy logger,
    typically when activating or deactivating logger-related features.
    

## _AstLogIPYExc {doc}

    An exception that is used only as a placeholder to indicate to the
    IPython exception-catching mechanism that the astropy
    exception-capturing is activated. It should not actually be used as
    an exception anywhere.
    

## Conf {doc}

    Configuration parameters for `astropy.logger`.
    

## _init_log {doc}
Initializes the Astropy log--in most circumstances this is called
    automatically when importing astropy.
    

## _teardown_log {doc}
Shut down exception and warning logging (if enabled) and clear all
    Astropy loggers from the logging module's cache.

    This involves poking some logging module internals, so much if it is 'at
    your own risk' and is allowed to pass silently if any exceptions occur.
    

## _teardown_log#try {lead}
Now for the fun stuff...

## AstropyLogger {doc}

    This class is used to set up the Astropy logging.

    The main functionality added by this class over the built-in
    logging.Logger class is the ability to keep track of the origin of the
    messages, the ability to enable logging of warnings.warn calls and
    exceptions, and the addition of colorized output and context managers to
    easily capture messages to a file or list.
    

## AstropyLogger._showwarning#if:not isinstance(args[0], AstropyWarning) {lead}
Bail out if we are not catching a warning from Astropy

## AstropyLogger._showwarning#if:type(warning) not in (AstropyWarning, AstropyUserWarning) {lead}
Deliberately not using isinstance here: We want to display
the class name only when it's not the default class,
AstropyWarning.  The name of subclasses of AstropyWarning should
be displayed.

## AstropyLogger._showwarning#assign:mod_name {lead}
Now that we have the module's path, we look through sys.modules to
find the module object and thus the fully-package-specified module
name.  The module.__file__ is the original source file name.

## AstropyLogger._showwarning#for:name, mod in list(sys.modules.items())/try/assign:path {lead}
Believe it or not this can fail in some cases:
https://github.com/astropy/astropy/issues/2671

## AstropyLogger.enable_warnings_logging {doc}

        Enable logging of warnings.warn() calls.

        Once called, any subsequent calls to ``warnings.warn()`` are
        redirected to this logger and emitted with level ``WARN``. Note that
        this replaces the output from ``warnings.warn``.

        This can be disabled with ``disable_warnings_logging``.
        

## AstropyLogger.disable_warnings_logging {doc}

        Disable logging of warnings.warn() calls.

        Once called, any subsequent calls to ``warnings.warn()`` are no longer
        redirected to this logger.

        This can be re-enabled with ``enable_warnings_logging``.
        

## AstropyLogger._excepthook#if:len(value.args) > 0 {lead}
include the the error type in the message.

## AstropyLogger.exception_logging_enabled {doc}

        Determine if the exception-logging mechanism is enabled.

        Returns
        -------
        exclog : bool
            True if exception logging is on, False if not.
        

## AstropyLogger.enable_exception_logging {doc}

        Enable logging of exceptions.

        Once called, any uncaught exceptions will be emitted with level
        ``ERROR`` by this logger, before being raised.

        This can be disabled with ``disable_exception_logging``.
        

## AstropyLogger.enable_exception_logging#if:ip is None/assign:self._excepthook_orig {lead}
standard python interpreter

## AstropyLogger.enable_exception_logging#if:ip is None/assign:sys.excepthook {post}
IPython has its own way of dealing with excepthook

## AstropyLogger.enable_exception_logging.ipy_exc_handler {lead}
We need to locally define the function here, because IPython
actually makes this a member function of their own class

## AstropyLogger.enable_exception_logging.ipy_exc_handler#call:self._excepthook {lead}
First use our excepthook

## AstropyLogger.enable_exception_logging.ipy_exc_handler#call:ipyshell.showtraceback {lead}
Now also do IPython's traceback

## AstropyLogger.enable_exception_logging#if:ip is None/else/call:ip.set_custom_exc {lead}
now register the function with IPython
note that we include _AstLogIPYExc so `disable_exception_logging`
knows that it's disabling the right thing

## AstropyLogger.enable_exception_logging#if:ip is None/else/assign:self._excepthook_orig {lead}
and set self._excepthook_orig to a no-op

## AstropyLogger.disable_exception_logging {doc}

        Disable logging of exceptions.

        Once called, any uncaught exceptions will no longer be emitted by this
        logger.

        This can be re-enabled with ``enable_exception_logging``.
        

## AstropyLogger.disable_exception_logging#if:ip is None/if:sys.excepthook != self._excepthook {lead}
standard python interpreter

## AstropyLogger.disable_exception_logging#if:ip is None/else/call:ip.set_custom_exc {lead}
IPython has its own way of dealing with exceptions

## AstropyLogger.enable_color {doc}

        Enable colorized output.
        

## AstropyLogger.disable_color {doc}

        Disable colorized output.
        

## AstropyLogger.log_to_file {doc}

        Context manager to temporarily log messages to a file.

        Parameters
        ----------
        filename : str
            The file to log messages to.
        filter_level : str
            If set, any log messages less important than ``filter_level`` will
            not be output to the file. Note that this is in addition to the
            top-level filtering for the logger, so if the logger has level
            'INFO', then setting ``filter_level`` to ``INFO`` or ``DEBUG``
            will have no effect, since these messages are already filtered
            out.
        filter_origin : str
            If set, only log messages with an origin starting with
            ``filter_origin`` will be output to the file.

        Notes
        -----
        By default, the logger already outputs log messages to a file set in
        the Astropy configuration file. Using this context manager does not
        stop log messages from being output to that file, nor does it stop log
        messages from being printed to standard output.

        Examples
        --------
        The context manager is used as::

            with logger.log_to_file('myfile.log'):
                # your code here
        

## AstropyLogger.log_to_list {doc}

        Context manager to temporarily log messages to a list.

        Parameters
        ----------
        filename : str
            The file to log messages to.
        filter_level : str
            If set, any log messages less important than ``filter_level`` will
            not be output to the file. Note that this is in addition to the
            top-level filtering for the logger, so if the logger has level
            'INFO', then setting ``filter_level`` to ``INFO`` or ``DEBUG``
            will have no effect, since these messages are already filtered
            out.
        filter_origin : str
            If set, only log messages with an origin starting with
            ``filter_origin`` will be output to the file.

        Notes
        -----
        Using this context manager does not stop log messages from being
        output to standard output.

        Examples
        --------
        The context manager is used as::

            with logger.log_to_list() as log_list:
                # your code here
        

## AstropyLogger._set_defaults {doc}

        Reset logger to its initial state.
        

## AstropyLogger._set_defaults#if:self.warnings_logging_enabled() {lead}
Reset any previously installed hooks

## AstropyLogger._set_defaults#for:handler in self.handlers[:] {lead}
Remove all previous handlers

## AstropyLogger._set_defaults#call:self.setLevel {lead}
Set levels

## AstropyLogger._set_defaults#assign:sh {lead}
Set up the stdout handler

## AstropyLogger._set_defaults#if:conf.log_to_file {lead}
Set up the main log file handler if requested (but this might fail if
configuration directory or log file is not writeable).

## AstropyLogger._set_defaults#if:conf.log_to_file/try~1 {lead}
"None" as a string because it comes from config

## StreamHandler {doc}

    A specialized StreamHandler that logs INFO and DEBUG messages to
    stdout, and all other messages to stderr.  Also provides coloring
    of the output, if enabled in the parent logger.
    

## StreamHandler.emit {doc}

        The formatter for stderr.
        

## StreamHandler.emit#if:record.levelno < logging.DEBUG or not _conf.use_color/else/import:.utils.console {lead}
Import utils.console only if necessary and at the latest because
the import takes a significant time [#4649]

## FilterOrigin {doc}
A filter for the record origin.

## ListHandler {doc}
A handler that can be used to capture the records in a list.
