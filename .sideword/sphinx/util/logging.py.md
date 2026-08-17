---
style: plain
---

## <module> {doc}

    sphinx.util.logging
    ~~~~~~~~~~~~~~~~~~~

    Logging utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## getLogger#assign:logger {lead}
add sphinx prefix to name forcely

## getLogger#assign:logger.disabled {lead}
Forcely enable logger

## getLogger#return {lead}
wrap logger by SphinxLoggerAdapter

## convert_serializable {doc}
Convert LogRecord serializable.

## convert_serializable#for:r in records/assign:r.msg {lead}
extract arguments to a message and clear them

## SphinxLogRecord {doc}
Log record class supporting location

## SphinxInfoLogRecord {doc}
Info log record class supporting location

## SphinxInfoLogRecord.prefix {trail}
do not show any prefix for INFO messages

## SphinxWarningLogRecord {doc}
Warning log record class supporting location

## SphinxLoggerAdapter {doc}
LoggerAdapter allowing ``type`` and ``subtype`` keywords.

## WarningStreamHandler {doc}
StreamHandler for warnings.

## NewLineStreamHandler {doc}
StreamHandler which switches line terminator by record.nonl flag.

## NewLineStreamHandler.terminator {lead}
skip appending terminator when nonl=True

## MemoryHandler {doc}
Handler buffering all logs.

## MemoryHandler.shouldFlush#return {trail}
never flush

## pending_warnings {doc}
Contextmanager to pend logging warnings temporary.

    Similar to :func:`pending_logging`.
    

## skip_warningiserror {doc}
contextmanager to skip WarningIsErrorFilter for a while.

## skip_warningiserror#if:skip is False/else/try/for:handler in logger.handlers/call:handler.filters.insert {lead}
use internal method; filters.insert() directly to install disabler
before WarningIsErrorFilter

## prefixed_warnings#for:handler in logger.handlers/else/yield {lead}
warning stream not found

## prefixed_warnings#if:prefix_filter/try {lead}
already prefixed

## prefixed_warnings#if:prefix_filter/else/try {lead}
not prefixed yet

## InfoFilter {doc}
Filter error and warning messages.

## is_suppressed_warning {doc}
Check the warning is suppressed or not.

## WarningSuppressor {doc}
Filter logs by `suppress_warnings`.

## WarningSuppressor.filter#try/except:AttributeError/assign:suppress_warnings {lead}
config is not initialized yet (ex. in conf.py)

## WarningIsErrorFilter {doc}
Raise exception if warning emitted.

## WarningIsErrorFilter.filter#if:getattr(record, 'skip_warningsiserror', False)/return {lead}
disabled by DisableWarningIsErrorFilter

## WarningIsErrorFilter.filter#if:getattr(record, 'skip_warningsiserror', False)/elif:self.app.warningiserror/try/except:(TypeError, ValueError)/assign:message {trail}
use record.msg itself

## DisableWarningIsErrorFilter {doc}
Disable WarningIsErrorFilter if this filter installed.

## MessagePrefixFilter {doc}
Prepend prefix to all records.

## OnceFilter {doc}
Show the message only once.

## SphinxLogRecordTranslator {doc}
Converts a log record to one Sphinx expects

    * Make a instance of SphinxLogRecord
    * docname to path if location given
    

## SphinxLogRecordTranslator.filter#if:isinstance(record, logging.LogRecord)/assign:record.__class__ {lead}
force subclassing to handle location

## InfoLogRecordTranslator {doc}
LogRecordTranslator for INFO level log records.

## WarningLogRecordTranslator {doc}
LogRecordTranslator for WARNING level log records.

## SafeEncodingWriter {doc}
Stream writer which ignores UnicodeEncodeError silently

## SafeEncodingWriter.write#try/except:UnicodeEncodeError/call:self.stream.write {lead}
stream accept only str, not bytes.  So, we encode and replace
non-encodable characters, then decode them.

## LastMessagesWriter {doc}
Stream writer which memories last 10 messages to save trackback

## setup {doc}
Setup root logger for Sphinx

## setup#for:handler in logger.handlers[:] {lead}
clear all handlers
