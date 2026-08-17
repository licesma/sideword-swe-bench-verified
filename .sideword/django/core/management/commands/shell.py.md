---
style: plain
---

## Command.python#assign:imported_objects {lead}
Set up a dictionary to serve as the environment for the shell.

## Command.python#if:not options['no_startup'] {lead}
We want to honor both $PYTHONSTARTUP and .pythonrc.py, so follow system
conventions and get $PYTHONSTARTUP first then .pythonrc.py.

## Command.python#if:not options['no_startup']/for:pythonrc in OrderedSet([os.environ.get("PYTHONSTARTUP"), os.path.expanduser('~/.pythonrc.py')])/try {lead}
Match the behavior of the cpython shell where an error in
PYTHONSTARTUP prints an exception and continues.

## Command.python#try~1 {lead}
By default, this will set up readline to do tab completion and to read and
write history to the .python_history file, but this can be overridden by
$PYTHONSTARTUP or ~/.pythonrc.py.

## Command.python#try~1/except:AttributeError/pass {lead}
Match the behavior of the cpython shell where a missing
sys.__interactivehook__ is ignored.

## Command.python#try~1/else/try/except:Exception/call:print {lead}
Match the behavior of the cpython shell where an error in
sys.__interactivehook__ prints a warning and the exception
and continues.

## Command.python#try~2 {lead}
Set up tab completion for objects imported by $PYTHONSTARTUP or
~/.pythonrc.py.

## Command.python#call:code.interact {lead}
Start the interactive interpreter.

## Command.handle#if:options['command'] {lead}
Execute the command and exit.

## Command.handle#if:sys.platform != 'win32' and not sys.stdin.isatty() and select.select([sys.stdin], [], [], 0)[0] {lead}
Execute stdin if it has anything to read and exit.
Not supported on Windows due to select.select() limitations.
