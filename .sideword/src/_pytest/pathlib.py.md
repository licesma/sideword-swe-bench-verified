---
style: sphinx
---

## ensure_reset_dir {doc}

    ensures the given path is an empty directory
    

## rmtree#if:force/call:shutil.rmtree {lead}
NOTE: ignore_errors might leave dead folders around.
      Python needs a rm -rf as a followup.

## find_prefixed {doc}
finds all elements in root that begin with the prefix, case insensitive

## extract_suffixes {doc}

    :param iter: iterator over path names
    :param prefix: expected prefix of the path names
    :returns: the parts of the paths following the prefix
    

## find_suffixes {doc}
combines find_prefixes and extract_suffixes
    

## parse_num {doc}
parses number path suffixes, returns -1 on error

## _max {doc}
needed due to python2.7 lacking the default argument for max

## _force_symlink {doc}
helper to create the current symlink

    it's full of race conditions that are reasonably ok to ignore
    for the context of best effort linking to the latest testrun

    the presumption being thatin case of much parallelism
    the inaccuracy is going to be acceptable
    

## make_numbered_dir {doc}
create a directory with an increased number as suffix for the given prefix

## make_numbered_dir#for:i in range(10)/assign:max_existing {lead}
try up to 10 times to create the folder

## create_cleanup_lock {doc}
crates a lock to prevent premature folder cleanup

## register_cleanup_lock_removal {doc}
registers a cleanup function for removing a lock, by default on atexit

## register_cleanup_lock_removal.cleanup_on_exit#if:current_pid != original_pid/return {lead}
fork

## maybe_delete_a_numbered_dir {doc}
removes a numbered directory if its lock can be obtained and it does not seem to be in use

## maybe_delete_a_numbered_dir#try/except:(OSError, EnvironmentError)/return {lead}
 known races:
 * other process did a cleanup at the same time
 * deletable folder was found
 * process cwd (Windows)

## maybe_delete_a_numbered_dir#try/finally/if:lock_path is not None {lead}
if we created the lock, ensure we remove it even if we failed
to properly remove the numbered dir

## ensure_deletable {doc}
checks if a lock exists and breaks it if its considered dead

## try_cleanup {doc}
tries to cleanup a folder if we can ensure it's deletable

## cleanup_candidates {doc}
lists candidates for numbered directories to be removed - follows py.path

## cleanup_numbered_dir {doc}
cleanup for lock driven numbered directories

## make_numbered_dir_with_cleanup {doc}
creates a numbered dir with a cleanup lock and removes old ones

## fnmatch_ex {doc}
FNMatcher port from py.path.common which works with PurePath() instances.

    The difference between this algorithm and PurePath.match() is that the latter matches "**" glob expressions
    for each part of the path, while this algorithm uses the whole path instead.

    For example:
        "tests/foo/bar/doc/test_foo.py" matches pattern "tests/**/doc/test*.py" with this algorithm, but not with
        PurePath.match().

    This algorithm was ported to keep backward-compatibility with existing settings which assume paths match according
    this logic.

    References:
    * https://bugs.python.org/issue29249
    * https://bugs.python.org/issue34731
    

## fnmatch_ex#if:iswin32 and sep not in pattern and posix_sep in pattern/assign:pattern {lead}
Running on Windows, the pattern has no Windows path separators,
and the pattern has one or more Posix path separators. Replace
the Posix path separators with the Windows path separator.
