---
style: plain
---

## searched_locations {lead}
To keep track on which directories the finder has searched the static files.

## BaseFinder {doc}

    A base file finder to be used for custom staticfiles finder classes.
    

## BaseFinder.find {doc}

        Given a relative file path, find an absolute file path.

        If the ``all`` parameter is False (default) return only the first found
        file path; if True, return a list of all found files paths.
        

## BaseFinder.list {doc}

        Given an optional list of paths to ignore, return a two item iterable
        consisting of the relative path and storage instance.
        

## FileSystemFinder {doc}

    A static files finder that uses the ``STATICFILES_DIRS`` setting
    to locate files.
    

## FileSystemFinder.locations {lead}
List of locations with static files

## FileSystemFinder.storages {lead}
Maps dir paths to an appropriate storage instance

## FileSystemFinder.find {doc}

        Look for files in the extra locations as defined in STATICFILES_DIRS.
        

## FileSystemFinder.find_location {doc}

        Find a requested static file in a location and return the found
        absolute path (or ``None`` if no match).
        

## FileSystemFinder.list {doc}

        List all files in all locations.
        

## FileSystemFinder.list#for:prefix, root in self.locations/if:os.path.isdir(root) {lead}
Skip nonexistent directories.

## AppDirectoriesFinder {doc}

    A static files finder that looks in the directory of each app as
    specified in the source_dir attribute.
    

## AppDirectoriesFinder.apps {lead}
The list of apps that are handled

## AppDirectoriesFinder.storages {lead}
Mapping of app names to storage instances

## AppDirectoriesFinder.list {doc}

        List all files in all app storages.
        

## AppDirectoriesFinder.list#for:storage in self.storages.values()/if:storage.exists('') {trail}
check if storage location exists

## AppDirectoriesFinder.find {doc}

        Look for files in the app directories.
        

## AppDirectoriesFinder.find_in_app {doc}

        Find a requested static file in an app's static locations.
        

## AppDirectoriesFinder.find_in_app#if:storage and storage.exists(path) {lead}
Only try to find a file if the source dir actually exists.

## BaseStorageFinder {doc}

    A base static files finder to be used to extended
    with an own storage class.
    

## BaseStorageFinder.__init__#if:not isinstance(self.storage, (Storage, LazyObject)) {lead}
Make sure we have a storage instance here.

## BaseStorageFinder.find {doc}

        Look for files in the default file storage, if it's local.
        

## BaseStorageFinder.list {doc}

        List all files of the storage.
        

## DefaultStorageFinder {doc}

    A static files finder that uses the default storage backend.
    

## find {doc}

    Find a static file with the given path using all enabled finders.

    If ``all`` is ``False`` (default), return the first matching
    absolute path (or ``None`` if no match). Otherwise return a list.
    

## find#return {lead}
No match.

## get_finder {doc}

    Import the staticfiles finder class described by import_path, where
    import_path is the full Python path to the class.
    
