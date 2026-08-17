---
style: sphinx
---

## <module> {doc}
 Access and control log capturing. 

## ColoredLevelFormatter {doc}

    Colorize the %(levelname)..s part of the log format passed to __init__.
    

## ColoredLevelFormatter.__init__#for:level, color_opts in self.LOGLEVEL_COLOROPTS.items()/assign:color_kwargs {lead}
add ANSI escape sequences around the formatted levelname

## get_option_ini#for:name in names/assign:ret/arg:name {trail}
'default' arg won't work as expected

## pytest_addoption {doc}
Add options to control log capturing.

## catching_logs {doc}
Context manager that prepares the whole logging machinery properly.

## catching_logs#assign:add_new_handler {lead}
Adding the same handler twice would confuse logging system.
Just don't do that.

## LogCaptureHandler {doc}
A logging handler that stores log records and the log text.

## LogCaptureHandler.__init__ {doc}
Creates a new log handler.

## LogCaptureHandler.emit {doc}
Keep the log records in a list in addition to the log text.

## LogCaptureFixture {doc}
Provides access and control of log capturing.

## LogCaptureFixture.__init__ {doc}
Creates a new funcarg.

## LogCaptureFixture._initial_log_levels {lead}
dict of log name -> log level

## LogCaptureFixture._initial_log_levels {trail}
Dict[str, int]

## LogCaptureFixture._finalize {doc}
Finalizes the fixture.

        This restores the log levels changed by :meth:`set_level`.
        

## LogCaptureFixture._finalize#for:logger_name, level in self._initial_log_levels.items() {lead}
restore log levels

## LogCaptureFixture.handler {doc}

        :rtype: LogCaptureHandler
        

## LogCaptureFixture.get_records {doc}

        Get the logging records for one of the possible test phases.

        :param str when:
            Which test phase to obtain the records from. Valid values are: "setup", "call" and "teardown".

        :rtype: List[logging.LogRecord]
        :return: the list of captured records at the given stage

        .. versionadded:: 3.4
        

## LogCaptureFixture.text {doc}
Returns the log text.

## LogCaptureFixture.records {doc}
Returns the list of log records.

## LogCaptureFixture.record_tuples {doc}
Returns a list of a stripped down version of log records intended
        for use in assertion comparison.

        The format of the tuple is:

            (logger_name, log_level, message)
        

## LogCaptureFixture.messages {doc}
Returns a list of format-interpolated log messages.

        Unlike 'records', which contains the format string and parameters for interpolation, log messages in this list
        are all interpolated.
        Unlike 'text', which contains the output from the handler, log messages in this list are unadorned with
        levels, timestamps, etc, making exact comparisons more reliable.

        Note that traceback or stack info (from :func:`logging.exception` or the `exc_info` or `stack_info` arguments
        to the logging functions) is not included, as this is added by the formatter in the handler.

        .. versionadded:: 3.7
        

## LogCaptureFixture.clear {doc}
Reset the list of log records and the captured log text.

## LogCaptureFixture.set_level {doc}
Sets the level for capturing of logs. The level will be restored to its previous value at the end of
        the test.

        :param int level: the logger to level.
        :param str logger: the logger to update the level. If not given, the root logger level is updated.

        .. versionchanged:: 3.4
            The levels of the loggers changed by this function will be restored to their initial values at the
            end of the test.
        

## LogCaptureFixture.set_level#call:self._initial_log_levels.setdefault {lead}
save the original log-level to restore it during teardown

## LogCaptureFixture.at_level {doc}
Context manager that sets the level for capturing of logs. After the end of the 'with' statement the
        level is restored to its original value.

        :param int level: the logger to level.
        :param str logger: the logger to update the level. If not given, the root logger level is updated.
        

## caplog {doc}
Access and control log capturing.

    Captured logs are available through the following properties/methods::

    * caplog.text            -> string containing formatted log output
    * caplog.records         -> list of logging.LogRecord instances
    * caplog.record_tuples   -> list of (logger_name, level, message) tuples
    * caplog.clear()         -> clear captured records and formatted log output string
    

## get_actual_log_level {doc}
Return the actual logging level.

## get_actual_log_level#try/except:ValueError/raise:pytest.UsageError {lead}
Python logging does not recognise this as a logging level

## pytest_configure#decorator:pytest.hookimpl {lead}
run after terminalreporter/capturemanager are configured

## LoggingPlugin {doc}
Attaches to the logging module and captures log messages for each test.
    

## LoggingPlugin.__init__ {doc}
Creates a new plugin to capture log messages.

        The formatter can be safely shared across all handlers so
        create a single one for the entire test session here.
        

## LoggingPlugin.__init__#if:self._log_cli_enabled() and config.getoption("verbose") < 1 {lead}
enable verbose output automatically if live logging is enabled

## LoggingPlugin.live_logs_context {post}
Note that the lambda for the live_logs_context is needed because
live_logs_context can otherwise not be entered multiple times due
to limitations of contextlib.contextmanager.

## LoggingPlugin._setup_cli_logging#if:terminal_reporter is None/return {lead}
terminal reporter is disabled e.g. by pytest-xdist.

## LoggingPlugin._setup_cli_logging#assign:log_cli_handler {lead}
if capturemanager plugin is disabled, live logging still works.

## LoggingPlugin.set_log_path {doc}
Public method, which can set filename parameter for
        Logging.FileHandler(). Also creates parent directory if
        it does not exist.

        .. warning::
            Please considered as an experimental API.
        

## LoggingPlugin._log_cli_enabled {doc}
Return True if log_cli should be considered enabled, either explicitly
        or because --log-cli-level was given in the command-line.
        

## LoggingPlugin._runtest_for_main {doc}
Implements the internals of pytest_runtest_xxx() hook.

## LoggingPlugin._runtest_for_main#with:catching_logs( LogCaptureHandler(), formatter=self.formatter, level=self.log_level )/if:item is None/yield {trail}
run the test

## LoggingPlugin._runtest_for_main#with:catching_logs( LogCaptureHandler(), formatter=self.formatter, level=self.log_level )/try/yield {trail}
run test

## LoggingPlugin._runtest_for_main#with:catching_logs( LogCaptureHandler(), formatter=self.formatter, level=self.log_level )/if:self.print_logs/assign:log {lead}
Add a captured log section to the report.

## LoggingPlugin.pytest_sessionfinish#with:self.live_logs_context()/if:self.log_file_handler is not None/try/finally/call:self.log_file_handler.close {lead}
Close the FileHandler explicitly.
(logging.shutdown might have lost the weakref?!)

## LoggingPlugin.pytest_runtestloop {doc}
Runs all collected test items.

## LoggingPlugin.pytest_runtestloop#with:self.live_logs_context()/if:self.log_file_handler is not None/with:catching_logs(self.log_file_handler, level=self.log_file_level)/yield {trail}
run all the tests

## LoggingPlugin.pytest_runtestloop#with:self.live_logs_context()/if:self.log_file_handler is not None/else/yield {trail}
run all the tests

## _LiveLoggingStreamHandler {doc}

    Custom StreamHandler used by the live logging feature: it will write a newline before the first log message
    in each test.

    During live logging we must also explicitly disable stdout/stderr capturing otherwise it will get captured
    and won't appear in the terminal.
    

## _LiveLoggingStreamHandler.__init__ {doc}

        :param _pytest.terminal.TerminalReporter terminal_reporter:
        :param _pytest.capture.CaptureManager capture_manager:
        

## _LiveLoggingStreamHandler.reset {doc}
Reset the handler; should be called before the start of each test

## _LiveLoggingStreamHandler.set_when {doc}
Prepares for the given test phase (setup/call/teardown)
