---
style: plain
---

## <module> {doc}
Interactive debugging with PDB, the Python Debugger.

## _validate_usepdb_cls {doc}
Validate syntax of --pdbcls option.

## pytest_configure.fin {lead}
NOTE: not using pytest_unconfigure, since it might get called although
      pytest_configure was not (if another plugin raises UsageError).

## pytestPDB {doc}
Pseudo PDB that defers to the real pdb.

## pytestPDB._import_pdb_cls#if:not cls._config/return {lead}
Happens when using pytest.set_trace outside of a test.

## pytestPDB._import_pdb_cls#if:usepdb_cls/try/assign:parts {lead}
Handle --pdbcls=pdb:pdb.Pdb (useful e.g. with pdbpp).

## pytestPDB._get_pdb_wrapper_class.PytestPdbWrapper {lead}
Type ignored because mypy doesn't support "dynamic"
inheritance like this.

## pytestPDB._get_pdb_wrapper_class.PytestPdbWrapper.do_quit {doc}
Raise Exit outcome when quit command is used in pdb.

                This is a bit of a hack - it would be better if BdbQuit
                could be handled, but this would require to wrap the
                whole pytest run, and adjust the report etc.
                

## pytestPDB._get_pdb_wrapper_class.PytestPdbWrapper.setup {doc}
Suspend on setup().

                Needed after do_continue resumed, and entering another
                breakpoint again.
                

## pytestPDB._get_pdb_wrapper_class.PytestPdbWrapper.setup#if:not ret and self._continued/if:self._pytest_capman {lead}
pdb.setup() returns True if the command wants to exit
from the interaction: do not suspend capturing then.

## pytestPDB._get_pdb_wrapper_class.PytestPdbWrapper.get_stack#if:f is None/assign:i {lead}
Find last non-hidden frame.

## pytestPDB._init_pdb {doc}
Initialize PDB debugging, dropping any IO capturing.

## pytestPDB._init_pdb#if:cls._config/if:cls._recursive_debug == 0/assign:header {lead}
Handle header similar to pdb.set_trace in py37+.

## pytestPDB.set_trace {doc}
Invoke debugging via ``Pdb.set_trace``, dropping any IO capturing.

## wrap_pytest_function_for_tracing {doc}
Change the Python function object of the given Function item by a
    wrapper which actually enters pdb before calling the python function
    itself, effectively leaving the user in the pdb prompt in the first
    statement of the function.

## wrap_pytest_function_for_tracing.wrapper#decorator:functools.wraps {lead}
we can't just return `partial(pdb.runcall, testfunction)` because (on
python < 3.7.4) runcall's first param is `func`, which means we'd get
an exception if one of the kwargs to testfunction was called `func`.

## maybe_wrap_pytest_function_for_tracing {doc}
Wrap the given pytestfunct item for tracing support if --trace was given in
    the command line.

## _enter_pdb#assign:tw {lead}
XXX we re-use the TerminalReporter's terminalwriter
because this seems to avoid some encoding related troubles
for not completely clear reasons.

## _postmortem_traceback#if:isinstance(excinfo.value, UnexpectedException)/return {lead}
A doctest.UnexpectedException is not useful for post_mortem.
Use the underlying exception instead:

## _postmortem_traceback#if:isinstance(excinfo.value, UnexpectedException)/elif:isinstance(excinfo.value, ConftestImportFailure)/return {lead}
A config.ConftestImportFailure is not useful for post_mortem.
Use the underlying exception instead:
