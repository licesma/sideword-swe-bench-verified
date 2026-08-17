---
style: sphinx
---

## <module> {doc}
Access and control log capturing.

## ColoredLevelFormatter {doc}
A logging formatter which colorizes the %(levelname)..s part of the
    log format passed to __init__.

## ColoredLevelFormatter.add_color_level {doc}
Add or update color opts for a log level.

        :param level:
            Log level to apply a style to, e.g. ``logging.INFO``.
        :param color_opts:
            ANSI escape sequence color options. Capitalized colors indicates
            background color, i.e. ``'green', 'Yellow', 'bold'`` will give bold
            green text on yellow background.

        .. warning::
            This is an experimental API.
        

## ColoredLevelFormatter.add_color_level#assign:color_kwargs {lead}
add ANSI escape sequences around the formatted levelname

## PercentStyleMultiline {doc}
A logging style with special support for multiline messages.

    If the message of a record consists of multiple lines, this style
    formats the message as if each line were logged separately.
    

## PercentStyleMultiline._get_auto_indent {doc}
Determine the current auto indentation setting.

        Specify auto indent behavior (on/off/fixed) by passing in
        extra={"auto_indent": [value]} to the call to logging.log() or
        using a --log-auto-indent [value] command line or the
        log_auto_indent [value] config option.

        Default behavior is auto-indent off.

        Using the string "True" or "on" or the boolean True as the value
        turns auto indent on, using the string "False" or "off" or the
        boolean False or the int 0 turns it off, and specifying a
        positive integer fixes the indentation position to the value
        specified.

        Any other values for the option are invalid, and will silently be
        converted to the default.

        :param None|bool|int|str auto_indent_option:
            User specified option for indentation from command line, config
            or extra kwarg. Accepts int, bool or str. str option accepts the
            same range of values as boolean config options, as well as
            positive integers represented in str form.

        :returns:
            Indentation value, which can be
            -1 (automatically determine indentation) or
            0 (auto-indent turned off) or
            >0 (explicitly set indentation position).
        

## PercentStyleMultiline.format#if:"\n" in record.message/if:hasattr(record, "auto_indent")/assign:auto_indent {lead}
Passed in from the "extra={}" kwarg on the call to logging.log().

## PercentStyleMultiline.format#if:"\n" in record.message/if:auto_indent/if:auto_indent < 0/else/assign:indentation {lead}
Optimizes logging by allowing a fixed indentation.

## get_option_ini#for:name in names/assign:ret/arg:name {trail}
'default' arg won't work as expected

## pytest_addoption {doc}
Add options to control log capturing.

## catching_logs {lead}
Not using @contextmanager for performance reasons.

## catching_logs {doc}
Context manager that prepares the whole logging machinery properly.

## LogCaptureHandler {doc}
A logging handler that stores log records and the log text.

## LogCaptureHandler.__init__ {doc}
Create a new log handler.

## LogCaptureHandler.emit {doc}
Keep the log records in a list in addition to the log text.

## LogCaptureHandler.handleError#if:logging.raiseExceptions/raise {lead}
Fail the test if the log message is bad (emit failed).
The default behavior of logging is to print "Logging error"
to stderr with the call stack and some extra details.
pytest wants to make such mistakes visible during testing.

## LogCaptureFixture {doc}
Provides access and control of log capturing.

## LogCaptureFixture._initial_logger_levels {lead}
Dict of log name -> log level.

## LogCaptureFixture._finalize {doc}
Finalize the fixture.

        This restores the log levels changed by :meth:`set_level`.
        

## LogCaptureFixture._finalize#if:self._initial_handler_level is not None {lead}
Restore log levels.

## LogCaptureFixture.handler {doc}
Get the logging handler used by the fixture.

        :rtype: LogCaptureHandler
        

## LogCaptureFixture.get_records {doc}
Get the logging records for one of the possible test phases.

        :param str when:
            Which test phase to obtain the records from. Valid values are: "setup", "call" and "teardown".

        :returns: The list of captured records at the given stage.
        :rtype: List[logging.LogRecord]

        .. versionadded:: 3.4
        

## LogCaptureFixture.text {doc}
The formatted log text.

## LogCaptureFixture.records {doc}
The list of log records.

## LogCaptureFixture.record_tuples {doc}
A list of a stripped down version of log records intended
        for use in assertion comparison.

        The format of the tuple is:

            (logger_name, log_level, message)
        

## LogCaptureFixture.messages {doc}
A list of format-interpolated log messages.

        Unlike 'records', which contains the format string and parameters for
        interpolation, log messages in this list are all interpolated.

        Unlike 'text', which contains the output from the handler, log
        messages in this list are unadorned with levels, timestamps, etc,
        making exact comparisons more reliable.

        Note that traceback or stack info (from :func:`logging.exception` or
        the `exc_info` or `stack_info` arguments to the logging functions) is
        not included, as this is added by the formatter in the handler.

        .. versionadded:: 3.7
        

## LogCaptureFixture.clear {doc}
Reset the list of log records and the captured log text.

## LogCaptureFixture.set_level {doc}
Set the level of a logger for the duration of a test.

        .. versionchanged:: 3.4
            The levels of the loggers changed by this function will be
            restored to their initial values at the end of the test.

        :param int level: The level.
        :param str logger: The logger to update. If not given, the root logger.
        

## LogCaptureFixture.set_level#call:self._initial_logger_levels.setdefault {lead}
Save the original log-level to restore it during teardown.

## LogCaptureFixture.at_level {doc}
Context manager that sets the level for capturing of logs. After
        the end of the 'with' statement the level is restored to its original
        value.

        :param int level: The level.
        :param str logger: The logger to update. If not given, the root logger.
        

## caplog {doc}
Access and control log capturing.

    Captured logs are available through the following properties/methods::

    * caplog.messages        -> list of format-interpolated log messages
    * caplog.text            -> string containing formatted log output
    * caplog.records         -> list of logging.LogRecord instances
    * caplog.record_tuples   -> list of (logger_name, level, message) tuples
    * caplog.clear()         -> clear captured records and formatted log output string
    

## get_log_level_for_setting#try/except:ValueError/raise:UsageError {lead}
Python logging does not recognise this as a logging level

## pytest_configure#decorator:hookimpl {lead}
run after terminalreporter/capturemanager are configured

## LoggingPlugin {doc}
Attaches to the logging module and captures log messages for each test.

## LoggingPlugin.__init__ {doc}
Create a new plugin to capture log messages.

        The formatter can be safely shared across all handlers so
        create a single one for the entire test session here.
        

## LoggingPlugin.formatter {lead}
Report logging.

## LoggingPlugin.log_file_level {lead}
File logging.

## LoggingPlugin.log_cli_level {lead}
CLI/live logging.

## LoggingPlugin.log_cli_handler {lead}
if capturemanager plugin is disabled, live logging still works.

## LoggingPlugin._create_formatter#assign:color {lead}
Color option doesn't exist if terminal plugin is disabled.

## LoggingPlugin.set_log_path {doc}
Set the filename parameter for Logging.FileHandler().

        Creates parent directory if it does not exist.

        .. warning::
            This is an experimental API.
        

## LoggingPlugin.set_log_path#assign:stream {lead}
https://github.com/python/mypy/issues/11193

## LoggingPlugin._log_cli_enabled {doc}
Return whether live logging is enabled.

## LoggingPlugin._log_cli_enabled#if:terminal_reporter is None/return {lead}
terminal reporter is disabled e.g. by pytest-xdist.

## LoggingPlugin.pytest_runtestloop#if:self._log_cli_enabled() and self._config.getoption("verbose") < 1/assign:self._config.option.verbose {lead}
The verbose flag is needed to avoid messy test progress output.

## LoggingPlugin.pytest_runtestloop#with:catching_logs(self.log_cli_handler, level=self.log_cli_level)/with:catching_logs(self.log_file_handler, level=self.log_file_level)/yield {trail}
Run all the tests.

## LoggingPlugin._runtest_for {doc}
Implement the internals of the pytest_runtest_xxx() hooks.

## LoggingPlugin.pytest_unconfigure#call:self.log_file_handler.close {lead}
Close the FileHandler explicitly.
(logging.shutdown might have lost the weakref?!)

## _FileHandler {doc}
A logging FileHandler with pytest tweaks.

## _FileHandler.handleError#pass {lead}
Handled by LogCaptureHandler.

## _LiveLoggingStreamHandler {doc}
A logging StreamHandler used by the live logging feature: it will
    write a newline before the first log message in each test.

    During live logging we must also explicitly disable stdout/stderr
    capturing otherwise it will get captured and won't appear in the
    terminal.
    

## _LiveLoggingStreamHandler.stream {lead}
Officially stream needs to be a IO[str], but TerminalReporter
isn't. So force it.

## _LiveLoggingStreamHandler.reset {doc}
Reset the handler; should be called before the start of each test.

## _LiveLoggingStreamHandler.set_when {doc}
Prepare for the given test phase (setup/call/teardown).

## _LiveLoggingStreamHandler.handleError#pass {lead}
Handled by LogCaptureHandler.

## _LiveLoggingNullHandler {doc}
A logging handler used when live logging is disabled.

## _LiveLoggingNullHandler.handleError#pass {lead}
Handled by LogCaptureHandler.
