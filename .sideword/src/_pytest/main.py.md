---
style: plain
---

## <module> {doc}
Core implementation of the testing process: init, session, runtest loop.

## validate_basetemp#assign:msg {lead}
GH 7119

## validate_basetemp#if:not path {lead}
empty path

## validate_basetemp.is_ancestor {doc}
Return whether query is an ancestor of base.

## validate_basetemp#if:is_ancestor(Path.cwd(), Path(path).absolute()) {lead}
check if path is an ancestor of cwd

## validate_basetemp#if:is_ancestor(Path.cwd().resolve(), Path(path).resolve()) {lead}
check symlinks for ancestors

## wrap_session {doc}
Skeleton command line program.

## wrap_session#try/finally/assign:excinfo {lead}
Explicitly break reference cycle.

## _main {doc}
Default command line protocol for initialization, session,
    running tests and reporting.

## _in_venv {doc}
Attempt to detect if ``path`` is the root of a Virtual Environment by
    checking for the existence of the appropriate activate script.

## Interrupted {doc}
Signals that the test run was interrupted.

## Interrupted.__module__ {trail}
For py3.

## Failed {doc}
Signals a stop as failed test run.

## Session._setupstate {lead}
Set on the session by runner.pytest_sessionstart.

## Session._fixturemanager {lead}
Set on the session by fixtures.pytest_sessionstart.

## Session.startpath {doc}
The path from which pytest was invoked.

        .. versionadded:: 7.0.0
        

## Session._node_location_to_relpath#return {lead}
bestrelpath is a quite slow function.

## Session.isinitpath#assign:path_ {lead}
Optimization: Path(Path(...)) is much slower than isinstance.

## Session.gethookproxy#assign:path {lead}
Optimization: Path(Path(...)) is much slower than isinstance.

## Session.gethookproxy#assign:my_conftestmodules {lead}
Check if we have the common case of running
hooks with all conftest.py files.

## Session.gethookproxy#if:remove_mods/import:.config.compat {lead}
One or more conftests are not in use at this fspath.

## Session.gethookproxy#if:remove_mods/else/assign:proxy {lead}
All plugins are active for this fspath.

## Session.perform_collect~3 {doc}
Perform the collection phase for this session.

        This is called by the default :hook:`pytest_collection` hook
        implementation; see the documentation of this hook for more details.
        For testing purposes, it may also be called directly on a fresh
        ``Session``.

        This function normally recursively expands any collectors collected
        from the session to their items, and only items are returned. For
        testing purposes, this may be suppressed by passing ``genitems=False``,
        in which case the return value contains these collectors unexpanded,
        and ``session.items`` is empty.
        

## Session.collect#assign:node_cache1 {lead}
Keep track of any collected nodes in here, so we don't duplicate fixtures.

## Session.collect#assign:matchnodes_cache {lead}
Keep track of any collected collectors in matchnodes paths, so they
are not collected more than once.

## Session.collect#assign:pkg_roots {lead}
Dirnames of pkgs with dunder-init files.

## Session.collect#for:argpath, names in self._initial_parts/if:not self.config.getoption("doctestmodules", False) {lead}
Start with a Session root, and delve to argpath item (dir or file)
and stack all Packages found on the way.
No point in finding packages when collecting doctests.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir() {lead}
If it's a directory argument, recurse and look for any Subpackages.
Let the Package collector deal with subnodes, don't collect here.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/for:direntry in visit(str(argpath), self._recurse)/if:dirpath not in seen_dirs/call:seen_dirs.add {lead}
Collect packages first.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/for:direntry in visit(str(argpath), self._recurse)/if:str(dirpath) in pkg_roots/continue {lead}
Do not collect packages here.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/else/while:work/for:node in matchnodes/if:rep.passed/for:r in rep.result/if:r.name == matchnames[0] or r.name.split("[")[0] == matchnames[0] {lead}
TODO: Remove parametrized workaround once collection structure contains
parametrization.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/else/while:work/for:node in matchnodes/if:rep.passed/else/call:node.ihook.pytest_collectreport {lead}
Report collection failures here to avoid failing to run some test
specified in the command line because the module could not be
imported (#134).

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/else/if:argpath.name == "__init__.py" and isinstance(matching[0], Package) {lead}
If __init__.py was the only file requested, then the matched
node will be the corresponding Package (by default), and the
first yielded item will be the __init__ Module itself, so
just use that. If this special case isn't taken, then all the
files in the package will be yielded.

## Session.collect#for:argpath, names in self._initial_parts/if:argpath.is_dir()/else/if:argpath.name == "__init__.py" and isinstance(matching[0], Package)/try/except:StopIteration/pass {lead}
The package collects nothing with only an __init__.py
file in it, which gets ignored by the default
"python_files" option.

## search_pypath {doc}
Search sys.path for the given a dotted module name, and return its file system path.

## search_pypath#try/except:(AttributeError, ImportError, ValueError) {lead}
AttributeError: looks like package module, but actually filename
ImportError: module does not exist
ValueError: not a module name

## resolve_collection_argument {doc}
Parse path arguments optionally containing selection parts and return (fspath, names).

    Command-line arguments can point to files and/or directories, and optionally contain
    parts for specific tests selection, for example:

        "pkg/tests/test_foo.py::TestClass::test_foo"

    This function ensures the path exists, and returns a tuple:

        (Path("/full/path/to/pkg/tests/test_foo.py"), ["TestClass", "test_foo"])

    When as_pypath is True, expects that the command-line argument actually contains
    module paths instead of file-system paths:

        "pkg.tests.test_foo::TestClass::test_foo"

    In which case we search sys.path for a matching module, and then return the *path* to the
    found module.

    If the path doesn't exist, raise UsageError.
    If the path is a directory and selection parts are present, raise UsageError.
    
