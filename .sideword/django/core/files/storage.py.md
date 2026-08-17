---
style: plain
---

## Storage {doc}

    A base storage class, providing some default behaviors that all other
    storage systems can inherit or override, as necessary.
    

## Storage.open {lead}
The following methods represent a public interface to private methods.
These shouldn't be overridden by subclasses unless absolutely necessary.

## Storage.open {doc}

        Retrieves the specified file from storage.
        

## Storage.save {doc}

        Saves new content to the file specified by name. The content should be
        a proper File object or any python file-like object, ready to be read
        from the beginning.
        

## Storage.save#if:name is None {lead}
Get the proper name for the file, as it will actually be saved.

## Storage.get_valid_name {lead}
These methods are part of the public API, with default implementations.

## Storage.get_valid_name {doc}

        Returns a filename, based on the provided filename, that's suitable for
        use in the target storage system.
        

## Storage.get_available_name {doc}

        Returns a filename that's free on the target storage system, and
        available for new content to be written to.
        

## Storage.get_available_name#while:self.exists(name) or (max_length and len(name) > max_length) {lead}
If the filename already exists, add an underscore and a random 7
character alphanumeric string (before the file extension, if one
exists) to the filename until the generated filename doesn't exist.
Truncate original name if required, so the new filename does not
exceed the max_length.

## Storage.get_available_name#while:self.exists(name) or (max_length and len(name) > max_length)/assign:name {lead}
file_ext includes the dot.

## Storage.get_available_name#while:self.exists(name) or (max_length and len(name) > max_length)/assign:truncation {lead}
Truncate file_root if max_length exceeded.

## Storage.get_available_name#while:self.exists(name) or (max_length and len(name) > max_length)/if:truncation > 0/if:not file_root {lead}
Entire file_root was truncated in attempt to find an available filename.

## Storage.generate_filename {doc}

        Validate the filename by calling get_valid_name() and return a filename
        to be passed to the save() method.
        

## Storage.generate_filename#assign:dirname, filename {lead}
`filename` may include a path as returned by FileField.upload_to.

## Storage.path {doc}

        Returns a local filesystem path where the file can be retrieved using
        Python's built-in open() function. Storage systems that can't be
        accessed using open() should *not* implement this method.
        

## Storage.delete {lead}
The following methods form the public API for storage systems, but with
no default implementations. Subclasses must implement *all* of these.

## Storage.delete {doc}

        Deletes the specified file from the storage system.
        

## Storage.exists {doc}

        Returns True if a file referenced by the given name already exists in the
        storage system, or False if the name is available for a new file.
        

## Storage.listdir {doc}

        Lists the contents of the specified path, returning a 2-tuple of lists;
        the first item being directories, the second item being files.
        

## Storage.size {doc}

        Returns the total size, in bytes, of the file specified by name.
        

## Storage.url {doc}

        Returns an absolute URL where the file's contents can be accessed
        directly by a Web browser.
        

## Storage.accessed_time {doc}

        Returns the last accessed time (as datetime object) of the file
        specified by name. Deprecated: use get_accessed_time() instead.
        

## Storage.created_time {doc}

        Returns the creation time (as datetime object) of the file
        specified by name. Deprecated: use get_created_time() instead.
        

## Storage.modified_time {doc}

        Returns the last modified time (as datetime object) of the file
        specified by name. Deprecated: use get_modified_time() instead.
        

## Storage.get_accessed_time {doc}

        Return the last accessed time (as a datetime) of the file specified by
        name. The datetime will be timezone-aware if USE_TZ=True.
        

## Storage.get_accessed_time#call:warnings.warn {lead}
At the end of the deprecation:
raise NotImplementedError('subclasses of Storage must provide a get_accessed_time() method')

## Storage.get_created_time {doc}

        Return the creation time (as a datetime) of the file specified by name.
        The datetime will be timezone-aware if USE_TZ=True.
        

## Storage.get_created_time#call:warnings.warn {lead}
At the end of the deprecation:
raise NotImplementedError('subclasses of Storage must provide a get_created_time() method')

## Storage.get_modified_time {doc}

        Return the last modified time (as a datetime) of the file specified by
        name. The datetime will be timezone-aware if USE_TZ=True.
        

## Storage.get_modified_time#call:warnings.warn {lead}
At the end of the deprecation:
raise NotImplementedError('subclasses of Storage must provide a get_modified_time() method')

## _possibly_make_aware {doc}

    Convert a datetime object in the local timezone to aware
    in UTC, if USE_TZ is True.
    

## _possibly_make_aware#if:settings.USE_TZ {lead}
This function is only needed to help with the deprecations above and can
be removed in Django 2.0, RemovedInDjango20Warning.

## FileSystemStorage {doc}

    Standard filesystem storage
    

## FileSystemStorage._clear_cached_properties {doc}
Reset setting based property values.

## FileSystemStorage._save#assign:directory {lead}
Create any intermediate directories that do not exist.
Note that there is a race between os.path.exists and os.makedirs:
if os.makedirs fails with EEXIST, the directory was created
concurrently, and we can continue normally. Refs #16082.

## FileSystemStorage._save#if:not os.path.exists(directory)/try/if:self.directory_permissions_mode is not None/assign:old_umask {lead}
os.makedirs applies the global umask, so we reset it,
for consistency with file_permissions_mode behavior.

## FileSystemStorage._save#while:True {lead}
There's a potential race condition between get_available_name and
saving the file; it's possible that two threads might return the
same name, at which point all sorts of fun happens. So we need to
try to create the file, but if it already exists we have to go back
to get_available_name() and try again.

## FileSystemStorage._save#while:True/try/if:hasattr(content, 'temporary_file_path') {lead}
This file has a file path that we can move.

## FileSystemStorage._save#while:True/try/if:hasattr(content, 'temporary_file_path')/else {lead}
This is a normal uploadedfile that we can stream.

## FileSystemStorage._save#while:True/try/if:hasattr(content, 'temporary_file_path')/else/assign:flags {lead}
This fun binary flag incantation makes os.open throw an
OSError if the file already exists before we open it.

## FileSystemStorage._save#while:True/try/if:hasattr(content, 'temporary_file_path')/else/assign:fd {lead}
The current umask value is masked out by os.open!

## FileSystemStorage._save#while:True/try/except:OSError/if:e.errno == errno.EEXIST/assign:name {lead}
Ooops, the file exists. We need a new file name.

## FileSystemStorage._save#while:True/try/else/break {lead}
OK, the file save worked. Break out of the loop.

## FileSystemStorage._save#return {lead}
Store filenames with forward slashes, even on Windows.

## FileSystemStorage.delete#try {lead}
If the file exists, delete it from the filesystem.
If os.remove() fails with ENOENT, the file may have been removed
concurrently, and it's safe to continue normally.

## FileSystemStorage._datetime_from_timestamp {doc}

        If timezone support is enabled, make an aware datetime object in UTC;
        otherwise make a naive one in the local timezone.
        

## FileSystemStorage._datetime_from_timestamp#if:settings.USE_TZ/return {lead}
Safe to use .replace() because UTC doesn't have DST
