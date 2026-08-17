---
style: plain
---

## may_xfail#if:sys.platform.lower() == 'darwin' or os.name == 'nt'/return {lead}
sympy.utilities._compilation needs more testing on Windows and macOS
once those two platforms are reliably supported this xfail decorator
may be removed.

## CompileError {doc}
Failure to compile one or more C/C++ source files.

## get_abspath {doc}
 Returns the aboslute path.

    Parameters
    ==========

    path : str
        (relative) path.
    cwd : str
        Path to root of relative path.
    

## make_dirs {doc}
 Create directories (equivalent of ``mkdir -p``). 

## copy {doc}
 Variation of ``shutil.copy`` with extra options.

    Parameters
    ==========

    src : str
        Path to source file.
    dst : str
        Path to destination.
    only_update : bool
        Only copy if source is newer than destination
        (returns None if it was newer), default: ``False``.
    copystat : bool
        See ``shutil.copystat``. default: ``True``.
    cwd : str
        Path to working directory (root of relative paths).
    dest_is_dir : bool
        Ensures that dst is treated as a directory. default: ``False``
    create_dest_dirs : bool
        Creates directories if needed.

    Returns
    =======

    Path to the copied file.

    

## copy#if:cwd {trail}
Handle working directory

## copy#if:not os.path.exists(src) {trail}
Make sure source file extists

## copy#if:dest_is_dir~1 {lead}
We accept both (re)naming destination file _or_
passing a (possible non-existent) destination directory

## copy#if:only_update/if:not missing_or_other_newer(dst, src) {lead}
This function is not defined:
XXX: This branch is clearly not tested!

## glob_at_depth#for:root, dirs, filenames in os.walk(cwd)/for:fn in filenames/if:fnmatch.fnmatch(fn, filename_glob) {lead}
This is not tested:

## sha256_of_file {doc}
 Computes the SHA256 hash of a file.

    Parameters
    ==========

    path : string
        Path to file to compute hash of.
    nblocks : int
        Number of blocks to read per iteration.

    Returns
    =======

    hashlib sha256 hash object. Use ``.digest()`` or ``.hexdigest()``
    on returned object to get binary or hex encoded string.
    

## sha256_of_string {doc}
 Computes the SHA256 hash of a string. 

## pyx_is_cplus {doc}

    Inspect a Cython source file (.pyx) and look for comment line like:

    # distutils: language = c++

    Returns True if such a file is present in the file, else False.
    

## import_module_from_file {doc}
 Imports Python extension (from shared object file)

    Provide a list of paths in `only_if_newer_than` to check
    timestamps of dependencies. import_ raises an ImportError
    if any is newer.

    Word of warning: The OS may cache shared objects which makes
    reimporting same path of an shared object file very problematic.

    It will not detect the new time stamp, nor new checksum, but will
    instead silently use old module. Use unique names for this reason.

    Parameters
    ==========

    filename : str
        Path to shared object.
    only_if_newer_than : iterable of strings
        Paths to dependencies of the shared object.

    Raises
    ======

    ``ImportError`` if any of the files specified in ``only_if_newer_than`` are newer
    than the file given by filename.
    

## find_binary_of_command {doc}
 Finds binary first matching name among candidates.

    Calls ``which`` from shutils for provided candidates and returns
    first hit.

    Parameters
    ==========

    candidates : iterable of str
        Names of candidate commands

    Raises
    ======

    CompilerNotFoundError if no candidates match.
    

## unique_list {doc}
 Uniquify a list (skip duplicate items). 
