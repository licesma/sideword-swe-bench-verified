---
style: plain
---

## <module>#import:logging.config {trail}
needed when logging_config doesn't start with logging.config

## DEFAULT_LOGGING {lead}
Default logging for Django. This sends an email to the site admins on every
HTTP 500 error. Depending on DEBUG, all other log records are either sent to
the console (DEBUG=True) or discarded (DEBUG=False) by means of the
require_debug_true filter.

## configure_logging#if:logging_config/assign:logging_config_func {lead}
First find the logging configuration function ...

## configure_logging#if:logging_config/if:logging_settings {lead}
... then invoke it with the logging settings

## AdminEmailHandler {doc}
An exception log handler that emails log entries to site admins.

    If the request is passed as the first argument to the log record,
    request data will be provided in the email report.
    

## AdminEmailHandler.emit#assign:no_exc_record {lead}
Since we add a nicely formatted traceback on our own, create a copy
of the log record without the exception data.

## AdminEmailHandler.format_subject {doc}

        Escape CR and LF characters.
        

## CallbackFilter {doc}

    A logging filter that checks the return value of a given callable (which
    takes the record-to-be-logged as its only parameter) to decide whether to
    log a record.
    

## ServerFormatter.format#if:status_code/if:200 <= status_code < 300/assign:msg {lead}
Put 2XX first, since it should be the common case

## ServerFormatter.format#if:status_code/if:200 <= status_code < 300/else/assign:msg {lead}
Any 5XX, or any other status code
