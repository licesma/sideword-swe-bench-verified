---
style: plain
---

## pytest_unconfigure#if:fault_handler_stderr_key in config.stash {lead}
Close the dup file installed during pytest_configure.

## pytest_unconfigure#if:config.stash.get(fault_handler_originally_enabled_key, False)/call:faulthandler.enable {lead}
Re-enable the faulthandler if it was originally enabled.

## get_stderr_fileno#try/if:fileno == -1 {lead}
The Twisted Logger will return an invalid file descriptor since it is not backed
by an FD. So, let's also forward this to the same code path as with pytest-xdist.

## get_stderr_fileno#try/except:(AttributeError, io.UnsupportedOperation)/return {lead}
pytest-xdist monkeypatches sys.stderr with an object that is not an actual file.
https://docs.python.org/3/library/faulthandler.html#issue-with-file-descriptors
This is potentially dangerous, but the best we can do.

## pytest_enter_pdb {doc}
Cancel any traceback dumping due to timeout before entering pdb.

## pytest_exception_interact {doc}
Cancel any traceback dumping due to an interactive exception being
    raised.
