---
style: plain
---

## Command._ipython_pre_011 {doc}
Start IPython pre-0.11

## Command._ipython_pre_100 {doc}
Start IPython pre-1.0.0

## Command._ipython {doc}
Start IPython >= 1.0

## Command.ipython {doc}
Start any version of IPython

## Command.ipython#raise:ImportError {lead}
no IPython, raise ImportError

## Command.python#assign:imported_objects {lead}
Set up a dictionary to serve as the environment for the shell, so
that tab completion works on objects that are imported at runtime.

## Command.python#try {trail}
Try activating rlcompleter, because it's handy.

## Command.python#try/else/import:rlcompleter {lead}
We don't have to wrap the following import in a 'try', because
we already know 'readline' was imported successfully.

## Command.python#try/else/assign:readline_doc {lead}
Enable tab completion on systems using libedit (e.g. Mac OSX).
These lines are copied from Lib/site.py on Python 3.4.

## Command.python#if:not options['no_startup'] {lead}
We want to honor both $PYTHONSTARTUP and .pythonrc.py, so follow system
conventions and get $PYTHONSTARTUP first then .pythonrc.py.

## Command.handle#if:options['command'] {lead}
Execute the command and exit.
