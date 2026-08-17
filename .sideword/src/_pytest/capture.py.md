---
style: sphinx
---

## <module> {doc}

per-test stdout/stderr capturing mechanism.



## pytest_load_initial_conftests#call:early_config.add_cleanup {lead}
make sure that capturemanager is properly reset at final shutdown

## pytest_load_initial_conftests#call:capman.start_global_capturing {lead}
finally trigger conftest loading but while capturing (issue93)

## CaptureManager {doc}

    Capture plugin, manages that the appropriate capture method is enabled/disabled during collection and each
    test phase (setup, call, teardown). After each of those points, the captured output is obtained and
    attached to the collection/runtest report.

    There are two levels of capture:
    * global: which is enabled by default and can be suppressed by the ``-s`` option. This is always enabled/disabled
      during collection and each test phase.
    * fixture: when a test function or one of its fixture depend on the ``capsys`` or ``capfd`` fixtures. In this
      case special handling is needed to ensure the fixtures take precedence over the global capture.
    

## CaptureManager.is_globally_capturing {lead}
Global capturing control

## CaptureManager.resume_global_capture#if:self._global_capturing is not None {lead}
During teardown of the python process, and on rare occasions, capture
attributes can be `None` while trying to resume global capture.

## CaptureManager.suspend#call:self.suspend_fixture {lead}
Need to undo local capsys-et-al if it exists before disabling global capture.

## CaptureManager.activate_fixture {lead}
Fixture Control (it's just forwarding, think about removing this later)

## CaptureManager.activate_fixture {doc}
If the current item is using ``capsys`` or ``capfd``, activate them so they take precedence over
        the global capture.
        

## CaptureManager.deactivate_fixture {doc}
Deactivates the ``capsys`` or ``capfd`` fixture of this item, if any.

## CaptureManager.global_and_fixture_disabled#decorator:contextlib.contextmanager {lead}
Helper context managers

## CaptureManager.global_and_fixture_disabled {doc}
Context manager to temporarily disable global and current fixture capturing.

## CaptureManager.pytest_make_collect_report#decorator:pytest.hookimpl {lead}
Hooks

## capsys {doc}
Enable text capturing of writes to ``sys.stdout`` and ``sys.stderr``.

    The captured output is made available via ``capsys.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``text`` objects.
    

## capsysbinary {doc}
Enable bytes capturing of writes to ``sys.stdout`` and ``sys.stderr``.

    The captured output is made available via ``capsysbinary.readouterr()``
    method calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``bytes`` objects.
    

## capsysbinary#if:sys.version_info < (3,) {lead}
Currently, the implementation uses the python3 specific `.buffer`
property of CaptureIO.

## capfd {doc}
Enable text capturing of writes to file descriptors ``1`` and ``2``.

    The captured output is made available via ``capfd.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``text`` objects.
    

## capfdbinary {doc}
Enable bytes capturing of writes to file descriptors ``1`` and ``2``.

    The captured output is made available via ``capfd.readouterr()`` method
    calls, which return a ``(out, err)`` namedtuple.
    ``out`` and ``err`` will be ``byte`` objects.
    

## _install_capture_fixture_on_item {doc}

    Context manager which creates a ``CaptureFixture`` instance and "installs" it on
    the item/node of the given request. Used by ``capsys`` and ``capfd``.

    The CaptureFixture is added as attribute of the item because it needs to accessed
    by ``CaptureManager`` during its ``pytest_runtest_*`` hooks.
    

## _install_capture_fixture_on_item#call:capmanager.activate_fixture {lead}
Need to active this fixture right away in case it is being used by another fixture (setup phase).
If this fixture is being used only by a test function (call phase), then we wouldn't need this
activation, but it doesn't hurt.

## CaptureFixture {doc}

    Object returned by :py:func:`capsys`, :py:func:`capsysbinary`, :py:func:`capfd` and :py:func:`capfdbinary`
    fixtures.
    

## CaptureFixture._start#if:getattr(self, "_capture", None) is None {lead}
Start if not started yet

## CaptureFixture.readouterr {doc}
Read and return the captured output so far, resetting the internal buffer.

        :return: captured content as a namedtuple with ``out`` and ``err`` string attributes
        

## CaptureFixture._suspend {doc}
Suspends this fixture's own capturing temporarily.

## CaptureFixture._resume {doc}
Resumes this fixture's own capturing temporarily.

## CaptureFixture.disabled {doc}
Temporarily disables capture while inside the 'with' block.

## safe_text_dupfile {doc}
 return an open text file object that's a duplicate of f on the
        FD-level if possible.
    

## safe_text_dupfile#try/except:Exception/if:"b" not in getattr(f, "mode", "") and hasattr(f, "encoding")/return {lead}
we seem to have a text stream, let's just use it

## safe_text_dupfile#try/else/assign:f/arg:newfd {trail}
no buffering

## EncodedFile.errors {trail}
possibly needed by py3 code (issue555)

## EncodedFile.name {doc}
Ensure that file.name is a string.

## MultiCapture.pop_outerr_to_orig {doc}
 pop current snapshot out/err capture and flush to orig streams. 

## MultiCapture.stop_capturing {doc}
 stop capturing and reset capturing streams 

## MultiCapture.readouterr {doc}
 return snapshot unicode value of stdout/stderr capturings. 

## FDCaptureBinary {doc}
Capture IO to/from a given os-level filedescriptor.

    snap() produces `bytes`
    

## FDCaptureBinary.start {doc}
 Start capturing on targetfd using memorized tmpfile. 

## FDCaptureBinary.done {doc}
 stop capturing, restore streams, return original capture file,
        seeked to position zero. 

## FDCaptureBinary.writeorg {doc}
 write to original file descriptor. 

## FDCaptureBinary.writeorg#if:isinstance(data, six.text_type)/assign:data/arg:"utf8" {trail}
XXX use encoding of original stream

## FDCapture {doc}
Capture IO to/from a given os-level filedescriptor.

    snap() produces text
    

## DontReadFromInput {doc}
Temporary stub class.  Ideally when stdin is accessed, the
    capturing should be turned off, with possibly all data captured
    so far sent to the screen.  This should be configurable, though,
    because in automated test runs it is better to crash than
    hang indefinitely.
    

## _colorama_workaround {doc}

    Ensure colorama is imported so that it attaches to the correct stdio
    handles on Windows.

    colorama uses the terminal on import time. So if something does the
    first import of colorama while I/O capture is active, colorama will
    fail in various ways.
    

## _readline_workaround {doc}

    Ensure readline is imported so that it attaches to the correct stdio
    handles on Windows.

    Pdb uses readline support where available--when not running from the Python
    prompt, the readline module is not imported until running the pdb REPL.  If
    running pytest with the --pdb option this means the readline module is not
    imported until after I/O capture has been started.

    This is a problem for pyreadline, which is often used to implement readline
    support on Windows, as it does not attach to the correct handles for stdout
    and/or stdin if they have been redirected by the FDCapture mechanism.  This
    workaround ensures that readline is imported before I/O capture is setup so
    that it can attach to the actual stdin/out for the console.

    See https://github.com/pytest-dev/pytest/pull/1281
    

## _py36_windowsconsoleio_workaround {doc}

    Python 3.6 implemented unicode console handling for Windows. This works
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

    :param stream: in practice ``sys.stdout`` or ``sys.stderr``, but given
        here as parameter for unittesting purposes.

    See https://github.com/pytest-dev/py/issues/103
    

## _py36_windowsconsoleio_workaround#if:not hasattr(stream, "buffer") {lead}
bail out if ``stream`` doesn't seem like a proper ``io`` stream (#2666)

## _attempt_to_close_capture_file {doc}
Suppress IOError when closing the temporary file used for capturing streams in py27 (#2370)
