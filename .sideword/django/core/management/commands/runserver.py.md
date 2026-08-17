---
style: plain
---

## Command.requires_system_checks {lead}
Validation is called explicitly each time the server is reloaded.

## Command.execute#if:options['no_color']/assign:os.environ[str("DJANGO_COLORS")] {lead}
We rely on the environment because it's currently the only
way to reach WSGIRequestHandler. This seems an acceptable
compromise considering `runserver` runs indefinitely.

## Command.get_handler {doc}

        Returns the default WSGI handler for the runner.
        

## Command.run {doc}

        Runs the server, using the autoreloader if needed
        

## Command.inner_run#call:autoreload.raise_last_exception {lead}
If an exception was silenced in ManagementUtility.execute in order
to be raised in the child process, raise it now.

## Command.inner_run#assign:shutdown_message {lead}
'shutdown_message' is a stealth option.

## Command.inner_run#call:self.check_migrations {lead}
Need to check migrations here, so can't use the
requires_migrations_check attribute.

## Command.inner_run#try/except:socket.error/assign:ERRORS {lead}
Use helpful error messages instead of ugly tracebacks.

## Command.inner_run#try/except:socket.error/call:os._exit {lead}
Need to use an OS exit because sys.exit doesn't work in a thread

## BaseRunserverCommand {lead}
Kept for backward compatibility
