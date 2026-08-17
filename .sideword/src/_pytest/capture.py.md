---
style: sphinx
---

## <module> {doc}
Per-test stdout/stderr capturing mechanism.

## _colorama_workaround {doc}
Ensure colorama is imported so that it attaches to the correct stdio
    handles on Windows.

    colorama uses the terminal on import time. So if something does the
    first import of colorama while I/O capture is active, colorama will
    fail in various ways.
    

## _windowsconsoleio_workaround {doc}
Workaround for Windows Unicode console handling.

    Python 3.6 implemented Unicode console handling for Windows. This works
    by reading/writing to the raw console handle using
    ``{Read,Write}ConsoleW``.

    The problem is that we are going to ``dup2`` over the stdio file
    descriptors when doing ``FDCapture`` and this will ``CloseHandle`` the
    handles used by Python to write to the console. Though there is still some
    weirdness and the console handle seems to only be closed randomly and not
    on the first call to ``CloseHandle``, or maybe it gets reopened with the
    same handle value when we suspend capturing.

    The workaround in this case will reopen stdio with a different fd which
    also means a different handle by replicating the logic in
    "Py_lifecycle.c:initstdio/create_stdio".

    :param stream:
        In practice ``sys.stdout`` or ``sys.stderr``, but given
        here as parameter for unittesting purposes.

    See https://github.com/pytest-dev/py/issues/103.
    

## _windowsconsoleio_workaround#if:not hasattr(stream, "buffer") {lead}
Bail out if ``stream`` doesn't seem like a proper ``io`` stream (#2666).

## pytest_load_initial_conftests#call:early_config.add_cleanup {lead}
Make sure that capturemanager is properly reset at final shutdown.

## pytest_load_initial_conftests#call:capman.start_global_capturing {lead}
Finally trigger conftest loading but while capturing (issue #93).

## EncodedFile {lead}
IO Helpers.

## EncodedFile.name#return {lead}
Ensure that file.name is a string. Workaround for a Python bug
fixed in >=3.7.4: https://bugs.python.org/issue36015

## EncodedFile.mode#return {lead}
TextIOWrapper doesn't expose a mode, but at least some of our
tests check it.

## patchsysdict {lead}
Capture classes.

## FDCaptureBinary {doc}
Capture IO to/from a given OS-level file descriptor.

    snap() produces `bytes`.
    

## FDCaptureBinary.targetfd_invalid {lead}
FD capturing is conceptually simple -- create a temporary file,
redirect the FD to it, redirect back when done. But when the
target FD is invalid it throws a wrench into this lovely scheme.

Tests themselves shouldn't care if the FD is valid, FD capturing
should work regardless of external circumstances. So falling back
to just sys capturing is not a good option.

Further complications are the need to support suspend() and the
possibility of FD reuse (e.g. the tmpfile getting the very same
target FD). The following approach is robust, I believe.

## FDCaptureBinary.start {doc}
Start capturing on targetfd using memorized tmpfile.

## FDCaptureBinary.done {doc}
Stop capturing, restore streams, return original capture file,
        seeked to position zero.

## FDCaptureBinary.writeorg {doc}
Write to original file descriptor.

## FDCapture {doc}
Capture IO to/from a given OS-level file descriptor.

    snap() produces text.
    

## FDCapture.EMPTY_BUFFER {lead}
Ignore type because it doesn't match the type in the superclass (bytes).

## FDCapture.writeorg {doc}
Write to original file descriptor.

## FDCapture.writeorg#call:super().writeorg/arg:data.encode("utf-8")/arg:"utf-8" {trail}
XXX use encoding of original stream

## CaptureResult#decorator:final {lead~1}
MultiCapture

## CaptureResult#decorator:final {lead~2}
This class was a namedtuple, but due to mypy limitation[0] it could not be
made generic, so was replaced by a regular class which tries to emulate the
pertinent parts of a namedtuple. If the mypy limitation is ever lifted, can
make it a namedtuple again.
[0]: https://github.com/python/mypy/issues/685

## CaptureResult {doc}
The result of :method:`CaptureFixture.readouterr`.

## MultiCapture.pop_outerr_to_orig {doc}
Pop current snapshot out/err capture and flush to orig streams.

## MultiCapture.stop_capturing {doc}
Stop capturing and reset capturing streams.

## MultiCapture.is_started {doc}
Whether actively capturing -- not suspended or stopped.

## CaptureManager {lead}
CaptureManager and CaptureFixture

## CaptureManager {doc}
The capture plugin.

    Manages that the appropriate capture method is enabled/disabled during
    collection and each test phase (setup, call, teardown). After each of
    those points, the captured output is obtained and attached to the
    collection/runtest report.

    There are two levels of capture:

    * global: enabled by default and can be suppressed by the ``-s``
      option. This is always enabled/disabled during collection and each test
      phase.

    * fixture: when a test function or one of its fixture depend on the
      ``capsys`` or ``capfd`` fixtures. In this case special handling is
      needed to ensure the fixtures take precedence over the global capture.
    

## CaptureManager.is_globally_capturing {lead}
Global capturing control

## CaptureManager.resume_global_capture#if:self._global_capturing is not None {lead}
During teardown of the python process, and on rare occasions, capture
attributes can be `None` while trying to resume global capture.

## CaptureManager.suspend#call:self.suspend_fixture {lead}
Need to undo local capsys-et-al if it exists before disabling global capture.

## CaptureManager.set_fixture {lead}
Fixture Control

## CaptureManager.activate_fixture {doc}
If the current item is using ``capsys`` or ``capfd``, activate
        them so they take precedence over the global capture.

## CaptureManager.deactivate_fixture {doc}
Deactivate the ``capsys`` or ``capfd`` fixture of this item, if any.

## CaptureManager.global_and_fixture_disabled#decorator:contextlib.contextmanager {lead}
Helper context managers

## CaptureManager.global_and_fixture_disabled {doc}
Context manager to temporarily disable global and current fixture capturing.

## CaptureManager.pytest_make_collect_report#decorator:hookimpl {lead}
Hooks

## CaptureFixture {doc}
Object returned by the :fixture:`capsys`, :fixture:`capsysbinary`,
    :fixture:`capfd` and :fixture:`capfdbinary` fixtures.

## CaptureFixture.readouterr {doc}
Read and return the captured output so far, resetting the internal
        buffer.

        :returns:
            The captured content as a namedtuple with ``out`` and ``err``
            string attributes.
        

## CaptureFixture._suspend {doc}
Suspend this fixture's own capturing temporarily.

## CaptureFixture._resume {doc}
Resume this fixture's own capturing temporarily.

## CaptureFixture._is_started {doc}
Whether actively capturing -- not disabled or closed.

## CaptureFixture.disabled {doc}
Temporarily disable capturing while inside the ``with`` block.

## capsys#decorator:fixture {lead}
The fixtures.

## capsys {doc}
Enable text capturing of writes to ``sys.stdout`` and ``sys.stderr``.

    The captured output is made available via ``capsys.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``text`` objects.

    Returns an instance of :class:`CaptureFixture[str] <pytest.CaptureFixture>`.

    Example:

    .. code-block:: python

        def test_output(capsys):
            print("hello")
            captured = capsys.readouterr()
            assert captured.out == "hello\n"
    

## capsysbinary {doc}
Enable bytes capturing of writes to ``sys.stdout`` and ``sys.stderr``.

    The captured output is made available via ``capsysbinary.readouterr()``
    method calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``bytes`` objects.

    Returns an instance of :class:`CaptureFixture[bytes] <pytest.CaptureFixture>`.

    Example:

    .. code-block:: python

        def test_output(capsysbinary):
            print("hello")
            captured = capsysbinary.readouterr()
            assert captured.out == b"hello\n"
    

## capfd {doc}
Enable text capturing of writes to file descriptors ``1`` and ``2``.

    The captured output is made available via ``capfd.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``text`` objects.

    Returns an instance of :class:`CaptureFixture[str] <pytest.CaptureFixture>`.

    Example:

    .. code-block:: python

        def test_system_echo(capfd):
            os.system('echo "hello"')
            captured = capfd.readouterr()
            assert captured.out == "hello\n"
    

## capfdbinary {doc}
Enable bytes capturing of writes to file descriptors ``1`` and ``2``.

    The captured output is made available via ``capfd.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``byte`` objects.

    Returns an instance of :class:`CaptureFixture[bytes] <pytest.CaptureFixture>`.

    Example:

    .. code-block:: python

        def test_system_echo(capfdbinary):
            os.system('echo "hello"')
            captured = capfdbinary.readouterr()
            assert captured.out == b"hello\n"

    
