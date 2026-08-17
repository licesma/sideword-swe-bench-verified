---
style: plain
---

## <module> {doc}
 core implementation of testing process: init, session, runtest loop. 

## EXIT_OK {lead}
exitcodes for the command line

## pytest_addoption#call:group.addoption~5 {lead}
when changing this to --conf-cut-dir, config.py Conftest.setinitial
needs upgrading as well

## pytest_configure#assign:__import__("pytest").config/arg:config {trail}
compatibility

## wrap_session {doc}
Skeleton command line program

## wrap_session#try/finally/assign:excinfo {trail}
Explicitly break reference cycle.

## _main {doc}
 default command line protocol for initialization, session,
    running tests and reporting. 

## _in_venv {doc}
Attempts to detect if ``path`` is the root of a Virtual Environment by
    checking for the existence of the appropriate activate script

## _patched_find_module {doc}
Patch bug in pkgutil.ImpImporter.find_module

    When using pkgutil.find_loader on python<3.4 it removes symlinks
    from the path due to a call to os.path.realpath. This is not consistent
    with actually doing the import (in these versions, pkgutil and __import__
    did not share the same underlying code). This can break conftest
    discovery for pytest where symlinks are involved.

    The only supported python<3.4 by pytest is python 2.7.
    

## _patched_find_module#if:six.PY2 {trail}
python 3.4+ uses importlib instead

## _patched_find_module.find_module_patched#assign:subname {lead}
Note: we ignore 'path' argument since it is only used via meta_path

## _patched_find_module.find_module_patched#if:self.path is None/else/assign:path {lead}
original: path = [os.path.realpath(self.path)]

## NoMatch {doc}
 raised if matching cannot locate a matching names. 

## Interrupted {doc}
 signals an interrupted test run. 

## Interrupted.__module__ {trail}
for py3

## Failed {doc}
 signals a stop as failed test run. 

## Session._node_cache {lead}
Keep track of any collected nodes in here, so we don't duplicate fixtures

## Session._pkg_roots {lead}
Dirnames of pkgs with dunder-init files.

## Session._node_location_to_relpath#return {lead}
bestrelpath is a quite slow function

## Session.gethookproxy#assign:pm {lead}
check if we have the common case of running
hooks with all conftest.py files

## Session.gethookproxy#if:remove_mods/assign:proxy {lead}
one or more conftests are not in use at this fspath

## Session.gethookproxy#if:remove_mods/else/assign:proxy {lead}
all plugis are active for this fspath

## Session._perform_collect#if:self._notfound/for:arg, exc in self._notfound/call:errors.append/arg:"not found: %s\n%s" % (arg, line) {post}
XXX: test this

## Session.collect#for:initialpart in self._initialparts/try/except:NoMatch/call:self._notfound.append {lead}
we are inside a make_report hook so
we cannot directly pass through the exception

## Session._collect#if:not self.config.getoption("doctestmodules", False) {lead}
Start with a Session root, and delve to argpath item (dir or file)
and stack all Packages found on the way.
No point in finding packages when collecting doctests

## Session._collect#if:not self.config.getoption("doctestmodules", False)/for:parent in reversed(argpath.parts())/if:parent.isdir()/if:pkginit.isfile()/if:pkginit not in self._node_cache/if:col/assign:self._node_cache[col[0].fspath] {lead}
always store a list in the cache, matchnodes expects it

## Session._collect#if:argpath.check(dir=1) {lead}
If it's a directory argument, recurse and look for any Subpackages.
Let the Package collector deal with subnodes, don't collect here.

## Session._collect#if:argpath.check(dir=1)/for:path in argpath.visit( fil=self._visit_filter, rec=self._recurse, bf=True, sort=True )/if:dirpath not in seen_dirs/call:seen_dirs.add {lead}
Collect packages first.

## Session._collect#if:argpath.check(dir=1)/for:path in argpath.visit( fil=self._visit_filter, rec=self._recurse, bf=True, sort=True )/if:dirpath in self._pkg_roots/continue {lead}
Do not collect packages here.

## Session._collect#if:argpath.check(dir=1)/else/if:argpath.basename == "__init__.py" {lead}
If __init__.py was the only file requested, then the matched node will be
the corresponding Package, and the first yielded item will be the __init__
Module itself, so just use that. If this special case isn't taken, then all
the files in the package will be yielded.

## Session._tryconvertpyarg {doc}
Convert a dotted module name to path.

## Session._tryconvertpyarg#try~2 {lead}
This method is sometimes invoked when AssertionRewritingHook, which
does not define a get_filename method, is already in place:

## Session._tryconvertpyarg#try~2/except:AttributeError/assign:path {lead}
Retrieve path from AssertionRewritingHook:

## Session._parsearg {doc}
 return (fspath, names) tuple after checking the file exists. 

## Session._matchnodes#for:node in matching/if:rep.passed/for:x in rep.result/if:x.name == name or x.name.split("[")[0] == name {lead}
TODO: remove parametrized workaround once collection structure contains parametrization

## Session._matchnodes#for:node in matching/if:rep.passed/if:not has_matched and len(rep.result) == 1 and x.name == "()" {lead}
XXX accept IDs that don't have "()" for class instances

## Session._matchnodes#for:node in matching/if:rep.passed/else/call:node.ihook.pytest_collectreport {lead}
report collection failures here to avoid failing to run some test
specified in the command line because the module could not be
imported (#134)
