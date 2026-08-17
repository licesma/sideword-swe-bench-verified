---
style: plain
---

## <module> {doc}

Disk management utilities.


## <module> {lead}
Authors: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
         Lars Buitinck
Copyright (c) 2010 Gael Varoquaux
License: BSD Style, 3 clauses.

## disk_used {doc}
 Return the disk usage in a directory.

## disk_used#for:file in os.listdir(path) + ['.']/if:hasattr(stat, 'st_blocks')/else/assign:size {lead}
on some platform st_blocks is not available (e.g., Windows)
approximate by rounding to next multiple of 512

## disk_used#return {lead}
We need to convert to int to avoid having longs on some systems (we
don't want longs to avoid problems we SQLite)

## memstr_to_bytes {doc}
 Convert a memory text to its value in bytes.
    

## mkdirp {doc}
Ensure directory d exists (like mkdir -p on Unix)
    No guarantee that the directory is writable.
    

## RM_SUBDIRS_RETRY_TIME {lead}
if a rmtree operation fails in rm_subdirs, wait for this much time (in secs),
then retry up to RM_SUBDIRS_N_RETRY times. If it still fails, raise the
exception. this mecanism ensures that the sub-process gc have the time to
collect and close the memmaps before we fail.

## rm_subdirs {doc}
Remove all subdirectories in this path.

    The directory indicated by `path` is left in place, and its subdirectories
    are erased.

    If onerror is set, it is called to handle the error with arguments (func,
    path, exc_info) where func is os.listdir, os.remove, or os.rmdir;
    path is the argument to that function that caused it to fail; and
    exc_info is a tuple returned by sys.exc_info().  If onerror is None,
    an exception is raised.
    

## rm_subdirs#assign:names {lead}
NOTE this code is adapted from the one in shutil.rmtree, and is
just as fast

## delete_folder {doc}
Utility function to cleanup a temporary folder if it still exists.

## delete_folder#if:os.path.isdir(folder_path)/if:onerror is not None/else/assign:err_count {lead}
allow the rmtree to fail once, wait and re-try.
if the error is raised again, fail
