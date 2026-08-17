---
style: plain
---

## <module> {doc}
 interactive debugging with PDB, the Python Debugger. 

## _validate_usepdb_cls {doc}
Validate syntax of --pdbcls option.

## _import_pdbcls#try/assign:parts {lead}
Handle --pdbcls=pdb:pdb.Pdb (useful e.g. with pdbpp).

## pytest_configure.fin {lead}
NOTE: not using pytest_unconfigure, since it might get called although
      pytest_configure was not (if another plugin raises UsageError).

## pytestPDB {doc}
 Pseudo PDB that defers to the real pdb. 

## pytestPDB._init_pdb {doc}
 Initialize PDB debugging, dropping any IO capturing. 

## pytestPDB._init_pdb#if:cls._pluginmanager is not None/if:cls._recursive_debug == 0/assign:header {lead}
Handle header similar to pdb.set_trace in py37+.

## pytestPDB._init_pdb.PytestPdbWrapper.do_quit {doc}
Raise Exit outcome when quit command is used in pdb.

                    This is a bit of a hack - it would be better if BdbQuit
                    could be handled, but this would require to wrap the
                    whole pytest run, and adjust the report etc.
                    

## pytestPDB._init_pdb.PytestPdbWrapper.setup {doc}
Suspend on setup().

                    Needed after do_continue resumed, and entering another
                    breakpoint again.
                    

## pytestPDB._init_pdb.PytestPdbWrapper.setup#if:not ret and self._continued/if:self._pytest_capman {lead}
pdb.setup() returns True if the command wants to exit
from the interaction: do not suspend capturing then.

## pytestPDB.set_trace {doc}
Invoke debugging via ``Pdb.set_trace``, dropping any IO capturing.

## _enter_pdb#assign:tw {lead}
XXX we re-use the TerminalReporter's terminalwriter
because this seems to avoid some encoding related troubles
for not completely clear reasons.

## _postmortem_traceback#if:isinstance(excinfo.value, UnexpectedException)/return {lead}
A doctest.UnexpectedException is not useful for post_mortem.
Use the underlying exception instead:
