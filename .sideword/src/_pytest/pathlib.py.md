---
style: sphinx
---

## _IGNORED_ERRORS {lead~1}
The following function, variables and comments were
copied from cpython 3.9 Lib/pathlib.py file.

## _IGNORED_ERRORS {lead~2}
EBADF - guard against macOS `stat` throwing EBADF

## _IGNORED_WINERRORS#item:21 {trail}
ERROR_NOT_READY - drive exists but is not accessible

## _IGNORED_WINERRORS#item:1921 {trail}
ERROR_CANT_RESOLVE_FILENAME - fix for broken symlink pointing to itself

## on_rm_rf_error {doc}
Handle known read-only errors during rmtree.

    The returned value is used only by our own tests.
    

## on_rm_rf_error#if:isinstance(excvalue, FileNotFoundError) {lead}
Another process removed the file in the middle of the "rm_rf" (xdist for example).
More context: https://github.com/pytest-dev/pytest/issues/5974#issuecomment-543799018

## on_rm_rf_error#import:stat {lead}
Chmod + retry.

## on_rm_rf_error#assign:p {lead}
For files, we need to recursively go upwards in the directories to
ensure they all are also writable.

## on_rm_rf_error#if:p.is_file()/for:parent in p.parents/if:parent == start_path {lead}
Stop when we reach the original path passed to rm_rf.

## ensure_extended_length_path {doc}
Get the extended-length version of a path (Windows).

    On Windows, by default, the maximum length of a path (MAX_PATH) is 260
    characters, and operations on paths longer than that fail. But it is possible
    to overcome this by converting the path to "extended-length" form before
    performing the operation:
    https://docs.microsoft.com/en-us/windows/win32/fileio/naming-a-file#maximum-path-length-limitation

    On Windows, this function returns the extended-length absolute version of path.
    On other platforms it returns path unchanged.
    

## get_extended_length_path_str {doc}
Convert a path to a Windows extended length path.

## get_extended_length_path_str#if:path.startswith("\\\\") {lead}
UNC

## rm_rf {doc}
Remove the path contents recursively, even if some elements
    are read-only.

## find_prefixed {doc}
Find all elements in root that begin with the prefix, case insensitive.

## extract_suffixes {doc}
Return the parts of the paths following the prefix.

    :param iter: Iterator over path names.
    :param prefix: Expected prefix of the path names.
    

## find_suffixes {doc}
Combine find_prefixes and extract_suffixes.

## parse_num {doc}
Parse number path suffixes, returns -1 on error.

## _force_symlink {doc}
Helper to create the current symlink.

    It's full of race conditions that are reasonably OK to ignore
    for the context of best effort linking to the latest test run.

    The presumption being that in case of much parallelism
    the inaccuracy is going to be acceptable.
    

## make_numbered_dir {doc}
Create a directory with an increased number as suffix for the given prefix.

## make_numbered_dir#for:i in range(10)/assign:max_existing {lead}
try up to 10 times to create the folder

## create_cleanup_lock {doc}
Create a lock to prevent premature folder cleanup.

## register_cleanup_lock_removal {doc}
Register a cleanup function for removing a lock, by default on atexit.

## register_cleanup_lock_removal.cleanup_on_exit#if:current_pid != original_pid/return {lead}
fork

## maybe_delete_a_numbered_dir {doc}
Remove a numbered directory if its lock can be obtained and it does
    not seem to be in use.

## maybe_delete_a_numbered_dir#try/except:OSError/return {lead}
 known races:
 * other process did a cleanup at the same time
 * deletable folder was found
 * process cwd (Windows)

## maybe_delete_a_numbered_dir#try/finally/if:lock_path is not None {lead}
If we created the lock, ensure we remove it even if we failed
to properly remove the numbered dir.

## ensure_deletable {doc}
Check if `path` is deletable based on whether the lock file is expired.

## ensure_deletable#try~1/except:OSError/return {lead}
we might not have access to the lock file at all, in this case assume
we don't have access to the entire directory (#7491).

## ensure_deletable#try~2/else/if:lock_time < consider_lock_dead_if_created_before/with:contextlib.suppress(OSError) {lead}
We want to ignore any errors while trying to remove the lock such as:
- PermissionDenied, like the file permissions have changed since the lock creation;
- FileNotFoundError, in case another pytest process got here first;
and any other cause of failure.

## try_cleanup {doc}
Try to cleanup a folder if we can ensure it's deletable.

## cleanup_candidates {doc}
List candidates for numbered directories to be removed - follows py.path.

## cleanup_numbered_dir {doc}
Cleanup for lock driven numbered directories.

## make_numbered_dir_with_cleanup {doc}
Create a numbered dir with a cleanup lock and remove old ones.

## make_numbered_dir_with_cleanup#for:i in range(10)/try/else/call:atexit.register {lead}
Register a cleanup for program exit

## fnmatch_ex {doc}
A port of FNMatcher from py.path.common which works with PurePath() instances.

    The difference between this algorithm and PurePath.match() is that the
    latter matches "**" glob expressions for each part of the path, while
    this algorithm uses the whole path instead.

    For example:
        "tests/foo/bar/doc/test_foo.py" matches pattern "tests/**/doc/test*.py"
        with this algorithm, but not with PurePath.match().

    This algorithm was ported to keep backward-compatibility with existing
    settings which assume paths match according this logic.

    References:
    * https://bugs.python.org/issue29249
    * https://bugs.python.org/issue34731
    

## fnmatch_ex#if:iswin32 and sep not in pattern and posix_sep in pattern/assign:pattern {lead}
Running on Windows, the pattern has no Windows path separators,
and the pattern has one or more Posix path separators. Replace
the Posix path separators with the Windows path separator.

## symlink_or_skip {doc}
Make a symlink, or skip the test in case symlinks are not supported.

## ImportMode {doc}
Possible values for `mode` parameter of `import_path`.

## ImportPathMismatchError {doc}
Raised on import_path() if there is a mismatch of __file__'s.

    This can happen when `import_path` is called multiple times with different filenames that has
    the same basename but reside in packages
    (for example "/tests1/test_foo.py" and "/tests2/test_foo.py").
    

## import_path {doc}
Import and return a module from the given path, which can be a file (a module) or
    a directory (a package).

    The import mechanism used is controlled by the `mode` parameter:

    * `mode == ImportMode.prepend`: the directory containing the module (or package, taking
      `__init__.py` files into account) will be put at the *start* of `sys.path` before
      being imported with `__import__.

    * `mode == ImportMode.append`: same as `prepend`, but the directory will be appended
      to the end of `sys.path`, if not already in `sys.path`.

    * `mode == ImportMode.importlib`: uses more fine control mechanisms provided by `importlib`
      to import the module, which avoids having to use `__import__` and muck with `sys.path`
      at all. It effectively allows having same-named test modules in different places.

    :param root:
        Used as an anchor when mode == ImportMode.importlib to obtain
        a unique name for the module being imported so it can safely be stored
        into ``sys.modules``.

    :raises ImportPathMismatchError:
        If after importing the given `path` and the module `__file__`
        are different. Only raised in `prepend` and `append` modes.
    

## import_path#if:mode is ImportMode.append {lead}
Change sys.path permanently: restoring it at the end of this function would cause surprising
problems because of delayed imports: for example, a conftest.py file imported by this function
might have local imports, which would fail at runtime if we restored sys.path.

## <module>#if:sys.platform.startswith("win") {lead}
Implement a special _is_same function on Windows which returns True if the two filenames
compare equal, to circumvent os.path.samefile returning False for mounts in UNC (#7678).

## module_name_from_path {doc}

    Return a dotted module name based on the given path, anchored on root.

    For example: path="projects/src/tests/test_foo.py" and root="/projects", the
    resulting module name will be "src.tests.test_foo".
    

## module_name_from_path#try/except:ValueError/assign:path_parts {lead}
If we can't get a relative path to root, use the full path, except
for the first part ("d:\\" or "/" depending on the platform, for example).

## module_name_from_path#try/else/assign:path_parts {lead}
Use the parts for the relative path to the root path.

## insert_missing_modules {doc}

    Used by ``import_path`` to create intermediate modules when using mode=importlib.

    When we want to import a module as "src.tests.test_foo" for example, we need
    to create empty modules "src" and "src.tests" after inserting "src.tests.test_foo",
    otherwise "src.tests.test_foo" is not importable by ``__import__``.
    

## insert_missing_modules#while:module_name/if:module_name not in modules/try/if:not sys.meta_path {lead}
If sys.meta_path is empty, calling import_module will issue
a warning and raise ModuleNotFoundError. To avoid the
warning, we check sys.meta_path explicitly and raise the error
ourselves to fall back to creating a dummy module.

## resolve_package_path {doc}
Return the Python package path by looking for the last
    directory upwards which still contains an __init__.py.

    Returns None if it can not be determined.
    

## visit {doc}
Walk a directory recursively, in breadth-first order.

    Entries at each directory level are sorted.
    

## visit#assign:entries {lead}
Skip entries with symlink loops and other brokenness, so the caller doesn't
have to deal with it.

## absolutepath {doc}
Convert a path to an absolute path using os.path.abspath.

    Prefer this over Path.resolve() (see #6523).
    Prefer this over Path.absolute() (not public, doesn't normalize).
    

## commonpath {doc}
Return the common part shared with the other path, or None if there is
    no common part.

    If one path is relative and one is absolute, returns None.
    

## bestrelpath {doc}
Return a string which is a relative path from directory to dest such
    that directory/bestrelpath == dest.

    The paths must be either both absolute or both relative.

    If no such path can be determined, returns dest.
    

## bestrelpath#assign:base {lead}
Find the longest common directory.

## bestrelpath#if:not base {lead}
Can be the case on Windows for two absolute paths on different drives.
Can be the case for two relative paths without common prefix.
Can be the case for a relative path and an absolute path.

## bestrelpath#return/arg:*([os.pardir] * len(reldirectory.parts)) {lead}
Back from directory to base.

## bestrelpath#return/arg:*reldest.parts {lead}
Forward from base to dest.

## copytree {lead}
Originates from py. path.local.copy(), with siginficant trims and adjustments.
TODO(py38): Replace with shutil.copytree(..., symlinks=True, dirs_exist_ok=True)

## copytree {doc}
Recursively copy a source directory to target.
