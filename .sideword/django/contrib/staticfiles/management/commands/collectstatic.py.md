---
style: plain
---

## Command {doc}

    Copies or symlinks static files from different locations to the
    settings.STATIC_ROOT.
    

## Command.set_options {doc}

        Set instance variables based on an options dict
        

## Command.collect {doc}

        Perform the bulk of the work of collectstatic.

        Split off from handle() to facilitate testing.
        

## Command.collect#for:finder in get_finders()/for:path, storage in finder.list(self.ignore_patterns)/if:getattr(storage, 'prefix', None) {lead}
Prefix the relative path if the source storage contains it

## Command.collect#if:self.post_process and hasattr(self.storage, 'post_process') {lead}
Storage backends may define a post_process() method.

## Command.collect#if:self.post_process and hasattr(self.storage, 'post_process')/for:original_path, processed_path, processed in processor/if:isinstance(processed, Exception)/call:self.stderr.write~2 {lead}
Add a blank line before the traceback, otherwise it's
too easy to miss the relevant part of the error message.

## Command.handle#if:self.is_local_storage() and self.storage.location/else/assign:should_warn_user {lead}
Destination files existence not checked; play it safe and warn.

## Command.log {doc}

        Small log helper
        

## Command.clear_dir {doc}

        Delete the given relative path using the destination storage backend.
        

## Command.clear_dir#for:f in files/if:self.dry_run/else/try/else/if:not os.path.exists(full_path) and os.path.lexists(full_path)/call:os.unlink {lead}
Delete broken symlinks

## Command.delete_file {doc}

        Check if the target file should be deleted if it already exists.
        

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/assign:target_last_modified {lead}
When was the target file modified last time?

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/except:(OSError, NotImplementedError, AttributeError)/pass {lead}
The storage doesn't support get_modified_time() or failed

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/else/try/assign:source_last_modified {lead}
When was the source file modified last time?

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/else/try/else/if:self.local {lead}
The full path of the target file

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/else/try/else/if:self.local/assign:can_skip_unmodified_files {lead}
If it's --link mode and the path isn't a link (i.e.
the previous collectstatic wasn't with --link) or if
it's non-link mode and the path is a link (i.e. the
previous collectstatic was with --link), the old
links/files must be deleted so it's not safe to skip
unmodified files.

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/else/try/else/if:self.local/else/assign:can_skip_unmodified_files {lead}
In remote storages, skipping is only based on the
modified times since symlinks aren't relevant.

## Command.delete_file#if:self.storage.exists(prefixed_path)/try/else/try/else/assign:file_is_unmodified {lead}
Avoid sub-second precision (see #14665, #19540)

## Command.delete_file#if:self.storage.exists(prefixed_path)/if:self.dry_run {lead}
Then delete the existing file if really needed

## Command.link_file {doc}

        Attempt to link ``path``
        

## Command.link_file#if:prefixed_path in self.symlinked_files {lead}
Skip this file if it was already copied earlier

## Command.link_file#if:not self.delete_file(path, prefixed_path, source_storage) {lead}
Delete the target file if needed or break

## Command.link_file#assign:source_path {lead}
The full path of the source file

## Command.link_file#if:self.dry_run {lead}
Finally link the file

## Command.copy_file {doc}

        Attempt to copy ``path`` with storage
        

## Command.copy_file#if:prefixed_path in self.copied_files {lead}
Skip this file if it was already copied earlier

## Command.copy_file#if:not self.delete_file(path, prefixed_path, source_storage) {lead}
Delete the target file if needed or break

## Command.copy_file#assign:source_path {lead}
The full path of the source file

## Command.copy_file#if:self.dry_run {lead}
Finally start copying
