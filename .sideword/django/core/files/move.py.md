---
style: plain
---

## _samefile#if:hasattr(os.path, 'samefile') {lead}
Macintosh, Unix.

## _samefile#return {lead}
All other platforms: check for same pathname.

## file_move_safe {doc}

    Move a file from one location to another in the safest way possible.

    First, try ``os.rename``, which is simple but will break across filesystems.
    If that fails, stream manually from one file to another in pure Python.

    If the destination file exists and ``allow_overwrite`` is ``False``, raise
    ``FileExistsError``.
    

## file_move_safe#if:_samefile(old_file_name, new_file_name) {lead}
There's no reason to move if we don't have to.

## file_move_safe#try~1/except:OSError/pass {lead}
OSError happens with os.rename() if moving to another filesystem or
when moving opened files on certain operating systems.

## file_move_safe#with:open(old_file_name, 'rb') {lead}
first open the old file, so that it won't go away

## file_move_safe#with:open(old_file_name, 'rb')/assign:fd {lead}
now open the new file, not forgetting allow_overwrite

## file_move_safe#try~2/except:PermissionError/if:e.errno != errno.EPERM {lead}
Certain filesystems (e.g. CIFS) fail to copy the file's metadata if
the type of the destination filesystem isn't the same as the source
filesystem; ignore that.

## file_move_safe#try~3/except:PermissionError/if:getattr(e, 'winerror', 0) != 32 {lead}
Certain operating systems (Cygwin and Windows)
fail when deleting opened files, ignore it.  (For the
systems where this happens, temporary files will be auto-deleted
on close anyway.)
