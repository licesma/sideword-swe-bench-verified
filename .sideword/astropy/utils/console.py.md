---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Utilities for console input and output.


## <module>#import:time {post}
concurrent.futures imports moved inside functions using them to avoid
import failure when running in pyodide/Emscripten

## _IPython {doc}
Singleton class given access to IPython streams, etc.

## _get_stdout {doc}

    This utility function contains the logic to determine what streams to use
    by default for standard out/err.

    Typically this will just return `sys.stdout`, but it contains additional
    logic for use in IPython on Windows to determine the correct stream to use
    (usually ``IPython.util.io.stdout`` but only if sys.stdout is a TTY).
    

## isatty {doc}

    Returns `True` if ``file`` is a tty.

    Most built-in Python file-like objects have an `isatty` member,
    but some user-defined types may not, so this assumes those are not
    ttys.
    

## isatty#if:getattr(file, 'name', None) == 'stdout' {lead}
File is an IPython OutStream. Check whether:
- File name is 'stdout'; or
- File wraps a Console

## isatty#if:hasattr(file, 'stream')/try {lead}
FIXME: pyreadline has no had new release since 2015, drop it when
       IPython minversion is 5.x.
On Windows, in IPython 2 the standard I/O streams will wrap
pyreadline.Console objects if pyreadline is available; this should
be considered a TTY.

## terminal_size {doc}

    Returns a tuple (height, width) containing the height and width of
    the terminal.

    This function will look for the width in height in multiple areas
    before falling back on the width and height in astropy's
    configuration.
    

## terminal_size#try/except:Exception/try/return {lead}
see if POSIX standard variables will work

## terminal_size#try/except:Exception/try/except:TypeError/assign:lines {lead}
fall back on configuration variables, or if not
set, (25, 80)

## _color_text {doc}

    Returns a string wrapped in ANSI color codes for coloring the
    text in a terminal::

        colored_text = color_text('Here is a message', 'blue')

    This won't actually effect the text until it is printed to the
    terminal.

    Parameters
    ----------
    text : str
        The string to return, bounded by the color codes.
    color : str
        An ANSI terminal color name. Must be one of:
        black, red, green, brown, blue, magenta, cyan, lightgrey,
        default, darkgrey, lightred, lightgreen, yellow, lightblue,
        lightmagenta, lightcyan, white, or '' (the empty string).
    

## _color_text#if:sys.platform == 'win32' and _IPython.OutStream is None/return {lead}
On Windows do not colorize text unless in IPython

## _decode_preferred_encoding {doc}
Decode the supplied byte string using the preferred encoding
    for the locale (`locale.getpreferredencoding`) or, if the default encoding
    is invalid, fall back first on utf-8, then on latin-1 if the message cannot
    be decoded with utf-8.
    

## _write_with_fallback {doc}
Write the supplied string with the given write function like
    ``write(s)``, but use a writer for the locale's preferred encoding in case
    of a UnicodeEncodeError.  Failing that attempt to write with 'utf-8' or
    'latin-1'.
    

## _write_with_fallback#try~1/except:UnicodeEncodeError/pass {lead}
Let's try the next approach...

## _write_with_fallback#call:write {lead}
If this doesn't work let the exception bubble up; I'm out of ideas

## color_print {doc}

    Prints colors and styles to the terminal uses ANSI escape
    sequences.

    ::

       color_print('This is the color ', 'default', 'GREEN', 'green')

    Parameters
    ----------
    positional args : str
        The positional arguments come in pairs (*msg*, *color*), where
        *msg* is the string to display and *color* is the color to
        display it in.

        *color* is an ANSI terminal color name.  Must be one of:
        black, red, green, brown, blue, magenta, cyan, lightgrey,
        default, darkgrey, lightred, lightgreen, yellow, lightblue,
        lightmagenta, lightcyan, white, or '' (the empty string).

    file : writable file-like, optional
        Where to write to.  Defaults to `sys.stdout`.  If file is not
        a tty (as determined by calling its `isatty` member, if one
        exists), no coloring will be included.

    end : str, optional
        The ending of the message.  Defaults to ``\\n``.  The end will
        be printed after resetting any color or font state.
    

## color_print#if:isatty(file) and conf.use_color/for:i in range(0, len(args), 2)/assign:write {lead}
Some file objects support writing unicode sensibly on some Python
versions; if this fails try creating a writer using the locale's
preferred encoding. If that fails too give up.

## strip_ansi_codes {doc}

    Remove ANSI color codes from the string.
    

## human_time {doc}

    Returns a human-friendly time string that is always exactly 6
    characters long.

    Depending on the number of seconds given, can be one of::

        1w 3d
        2d 4h
        1h 5m
        1m 4s
          15s

    Will be in color if console coloring is turned on.

    Parameters
    ----------
    seconds : int
        The number of seconds to represent

    Returns
    -------
    time : str
        A human-friendly representation of the given number of seconds
        that is always exactly 6 characters.
    

## human_file_size {doc}

    Returns a human-friendly string representing a file size
    that is 2-4 characters long.

    For example, depending on the number of bytes given, can be one
    of::

        256b
        64k
        1.1G

    Parameters
    ----------
    size : int
        The size of the file (in bytes)

    Returns
    -------
    size : str
        A human-friendly representation of the size of the file
    

## human_file_size#if:hasattr(size, 'unit')/import:astropy {lead}
Import units only if necessary because the import takes a
significant time [#4649]

## _mapfunc {doc}

    A function wrapper to support ProgressBar.map().
    

## ProgressBar {doc}

    A class to display a progress bar in the terminal.

    It is designed to be used either with the ``with`` statement::

        with ProgressBar(len(items)) as bar:
            for item in enumerate(items):
                bar.update()

    or as a generator::

        for item in ProgressBar(items):
            item.process()
    

## ProgressBar.__init__ {doc}

        Parameters
        ----------
        total_or_items : int or sequence
            If an int, the number of increments in the process being
            tracked.  If a sequence, the items to iterate over.

        ipython_widget : bool, optional
            If `True`, the progress bar will display as an IPython
            notebook widget.

        file : writable file-like, optional
            The file to write the progress bar to.  Defaults to
            `sys.stdout`.  If ``file`` is not a tty (as determined by
            calling its `isatty` member, if any, or special case hacks
            to detect the IPython console), the progress bar will be
            completely silent.
        

## ProgressBar.update {doc}

        Update progress bar via the console or notebook accordingly.
        

## ProgressBar.update#if:value is None {lead}
Update self.value

## ProgressBar.update#if:self._ipython_widget {lead}
Choose the appropriate environment

## ProgressBar._update_console {doc}

        Update the progress bar to the given value (out of the total
        given to the constructor).
        

## ProgressBar._update_ipython_widget {doc}

        Update the progress bar to the given value (out of a total
        given to the constructor).

        This method is for use in the IPython notebook 2+.
        

## ProgressBar._update_ipython_widget#if:not hasattr(self, '_widget') {lead}
Create and display an empty progress bar widget,
if none exists.

## ProgressBar._update_ipython_widget#if:not hasattr(self, '_widget')/import:IPython {lead}
Import only if an IPython widget, i.e., widget in iPython NB

## ProgressBar._update_ipython_widget#assign:frac {lead}
Calculate percent completion, and update progress bar

## ProgressBar.map {doc}
Map function over items while displaying a progress bar with percentage complete.

        The map operation may run in arbitrary order on the items, but the results are
        returned in sequential order.

        ::

            def work(i):
                print(i)

            ProgressBar.map(work, range(50))

        Parameters
        ----------
        function : function
            Function to call for each step

        items : sequence
            Sequence where each element is a tuple of arguments to pass to
            *function*.

        multiprocess : bool, int, optional
            If `True`, use the `multiprocessing` module to distribute each task
            to a different processor core. If a number greater than 1, then use
            that number of cores.

        ipython_widget : bool, optional
            If `True`, the progress bar will display as an IPython
            notebook widget.

        file : writable file-like, optional
            The file to write the progress bar to.  Defaults to
            `sys.stdout`.  If ``file`` is not a tty (as determined by
            calling its `isatty` member, if any), the scrollbar will
            be completely silent.

        step : int, optional
            Update the progress bar at least every *step* steps (default: 100).
            If ``multiprocess`` is `True`, this will affect the size
            of the chunks of ``items`` that are submitted as separate tasks
            to the process pool.  A large step size may make the job
            complete faster if ``items`` is very long.

        multiprocessing_start_method : str, optional
            Useful primarily for testing; if in doubt leave it as the default.
            When using multiprocessing, certain anomalies occur when starting
            processes with the "spawn" method (the only option on Windows);
            other anomalies occur with the "fork" method (the default on
            Linux).
        

## ProgressBar.map_unordered {doc}
Map function over items, reporting the progress.

        Does a `map` operation while displaying a progress bar with
        percentage complete. The map operation may run on arbitrary order
        on the items, and the results may be returned in arbitrary order.

        ::

            def work(i):
                print(i)

            ProgressBar.map(work, range(50))

        Parameters
        ----------
        function : function
            Function to call for each step

        items : sequence
            Sequence where each element is a tuple of arguments to pass to
            *function*.

        multiprocess : bool, int, optional
            If `True`, use the `multiprocessing` module to distribute each task
            to a different processor core. If a number greater than 1, then use
            that number of cores.

        ipython_widget : bool, optional
            If `True`, the progress bar will display as an IPython
            notebook widget.

        file : writable file-like, optional
            The file to write the progress bar to.  Defaults to
            `sys.stdout`.  If ``file`` is not a tty (as determined by
            calling its `isatty` member, if any), the scrollbar will
            be completely silent.

        step : int, optional
            Update the progress bar at least every *step* steps (default: 100).
            If ``multiprocess`` is `True`, this will affect the size
            of the chunks of ``items`` that are submitted as separate tasks
            to the process pool.  A large step size may make the job
            complete faster if ``items`` is very long.

        multiprocessing_start_method : str, optional
            Useful primarily for testing; if in doubt leave it as the default.
            When using multiprocessing, certain anomalies occur when starting
            processes with the "spawn" method (the only option on Windows);
            other anomalies occur with the "fork" method (the default on
            Linux).
        

## ProgressBar.map_unordered#import:concurrent.futures {lead}
concurrent.futures import here to avoid import failure when running
in pyodide/Emscripten

## Spinner {doc}

    A class to display a spinner in the terminal.

    It is designed to be used with the ``with`` statement::

        with Spinner("Reticulating splines", "green") as s:
            for item in enumerate(items):
                s.update()
    

## Spinner.__init__ {doc}

        Parameters
        ----------
        msg : str
            The message to print

        color : str, optional
            An ANSI terminal color name.  Must be one of: black, red,
            green, brown, blue, magenta, cyan, lightgrey, default,
            darkgrey, lightred, lightgreen, yellow, lightblue,
            lightmagenta, lightcyan, white.

        file : writable file-like, optional
            The file to write the spinner to.  Defaults to
            `sys.stdout`.  If ``file`` is not a tty (as determined by
            calling its `isatty` member, if any, or special case hacks
            to detect the IPython console), the spinner will be
            completely silent.

        step : int, optional
            Only update the spinner every *step* steps

        chars : str, optional
            The character sequence to use for the spinner
        

## Spinner._iterator#while:True/try/except:UnicodeError/assign:chars {lead}
If even _write_with_fallback failed for any reason just give
up on trying to use the unicode characters

## Spinner._iterator#while:True/try/except:UnicodeError/assign:try_fallback {trail}
No good will come of using this again

## Spinner.update {doc}
Update the spin wheel in the terminal.

        Parameters
        ----------
        value : int, optional
            Ignored (present just for compatibility with `ProgressBar.update`).

        

## ProgressBarOrSpinner {doc}

    A class that displays either a `ProgressBar` or `Spinner`
    depending on whether the total size of the operation is
    known or not.

    It is designed to be used with the ``with`` statement::

        if file.has_length():
            length = file.get_length()
        else:
            length = None
        bytes_read = 0
        with ProgressBarOrSpinner(length) as bar:
            while file.read(blocksize):
                bytes_read += blocksize
                bar.update(bytes_read)
    

## ProgressBarOrSpinner.__init__ {doc}

        Parameters
        ----------
        total : int or None
            If an int, the number of increments in the process being
            tracked and a `ProgressBar` is displayed.  If `None`, a
            `Spinner` is displayed.

        msg : str
            The message to display above the `ProgressBar` or
            alongside the `Spinner`.

        color : str, optional
            The color of ``msg``, if any.  Must be an ANSI terminal
            color name.  Must be one of: black, red, green, brown,
            blue, magenta, cyan, lightgrey, default, darkgrey,
            lightred, lightgreen, yellow, lightblue, lightmagenta,
            lightcyan, white.

        file : writable file-like, optional
            The file to write the to.  Defaults to `sys.stdout`.  If
            ``file`` is not a tty (as determined by calling its `isatty`
            member, if any), only ``msg`` will be displayed: the
            `ProgressBar` or `Spinner` will be silent.
        

## ProgressBarOrSpinner.update {doc}

        Update the progress bar to the given value (out of the total
        given to the constructor.
        

## print_code_line {doc}

    Prints a line of source code, highlighting a particular character
    position in the line.  Useful for displaying the context of error
    messages.

    If the line is more than ``width`` characters, the line is truncated
    accordingly and '…' characters are inserted at the front and/or
    end.

    It looks like this::

        there_is_a_syntax_error_here :
                                     ^

    Parameters
    ----------
    line : unicode
        The line of code to display

    col : int, optional
        The character in the line to highlight.  ``col`` must be less
        than ``len(line)``.

    file : writable file-like, optional
        Where to write to.  Defaults to `sys.stdout`.

    tabwidth : int, optional
        The number of spaces per tab (``'\\t'``) character.  Default
        is 8.  All tabs will be converted to spaces to ensure that the
        caret lines up with the correct column.

    width : int, optional
        The width of the display, beyond which the line will be
        truncated.  Defaults to 70 (this matches the default in the
        standard library's `textwrap` module).
    

## Getch {lead}
The following four Getch* classes implement unbuffered character reading from
stdin on Windows, linux, MacOSX.  This is taken directly from ActiveState
Code Recipes:
http://code.activestate.com/recipes/134892-getch-like-unbuffered-character-reading-from-stdin/


## Getch {doc}
Get a single character from standard input without screen echo.

    Returns
    -------
    char : str (one character)
    

## _GetchUnix.__init__#import:termios {lead}
import termios now or else you'll get the Unix
version on the Mac

## _GetchMacCarbon {doc}

    A function which returns the current ASCII key that is down;
    if no ASCII key is down, the null string is returned.  The
    page http://www.mactech.com/macintosh-c/chap02-1.html was
    very helpful in figuring out how to do this.
    

## _GetchMacCarbon.__init__#expr:Carbon.Evt {trail}
see if it has this (in Unix, it doesn't)

## _GetchMacCarbon.__call__#if:Carbon.Evt.EventAvail(0x0008)[0] == 0 {trail}
0x0008 is the keyDownMask

## _GetchMacCarbon.__call__#if:Carbon.Evt.EventAvail(0x0008)[0] == 0/else/assign:(what, msg, when, where, mod) {lead}

The event contains the following info:
(what,msg,when,where,mod)=Carbon.Evt.GetNextEvent(0x0008)[1]

The message (msg) contains the ASCII char which is
extracted with the 0x000000FF charCodeMask; this
number is converted to an ASCII character with chr() and
returned

