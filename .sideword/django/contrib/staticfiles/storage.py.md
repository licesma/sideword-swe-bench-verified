---
style: plain
---

## StaticFilesStorage {doc}

    Standard file system storage for static files.

    The defaults for ``location`` and ``base_url`` are
    ``STATIC_ROOT`` and ``STATIC_URL``.
    

## StaticFilesStorage.__init__#if:not location {lead}
FileSystemStorage fallbacks to MEDIA_ROOT when location
is empty, so we restore the empty value.

## HashedFilesMixin.file_hash {doc}

        Return a hash of the file with the given name and optional content.
        

## HashedFilesMixin.hashed_name#if:content is None/try/except:IOError/return {lead}
Handle directory paths and fragments

## HashedFilesMixin.hashed_name#if:'?#' in name and not unparsed_name[3] {lead}
Special casing for a @font-face hack, like url(myfont.eot?#iefix")
http://www.fontspring.com/blog/the-new-bulletproof-font-face-syntax

## HashedFilesMixin.url {doc}

        Return the real URL in DEBUG mode.
        

## HashedFilesMixin.url#if:settings.DEBUG and not force/else/if:urlsplit(clean_name).path.endswith('/') {trail}
don't hash paths

## HashedFilesMixin.url#assign:query_fragment {lead}
Special casing for a @font-face hack, like url(myfont.eot?#iefix")
http://www.fontspring.com/blog/the-new-bulletproof-font-face-syntax

## HashedFilesMixin.url#assign:query_fragment {trail}
[sic!]

## HashedFilesMixin.url_converter {doc}

        Return the custom URL converter for the given file name.
        

## HashedFilesMixin.url_converter.converter {doc}

            Convert the matched URL to a normalized and hashed URL.

            This requires figuring out which files the matched URL resolves
            to and calling the url() method of the storage.
            

## HashedFilesMixin.url_converter.converter#if:re.match(r'^[a-z]+:', url) {lead}
Ignore absolute/protocol-relative and data-uri URLs.

## HashedFilesMixin.url_converter.converter#if:url.startswith('/') and not url.startswith(settings.STATIC_URL) {lead}
Ignore absolute URLs that don't point to a static file (dynamic
CSS / JS?). Note that STATIC_URL cannot be empty.

## HashedFilesMixin.url_converter.converter#assign:url_path, fragment {lead}
Strip off the fragment so a path-like fragment won't interfere.

## HashedFilesMixin.url_converter.converter#if:url_path.startswith('/')/assert:url_path.startswith(settings.STATIC_URL) {lead}
Otherwise the condition above would have returned prematurely.

## HashedFilesMixin.url_converter.converter#if:url_path.startswith('/')/else/assign:source_name {lead}
We're using the posixpath module to mix paths and URLs conveniently.

## HashedFilesMixin.url_converter.converter#assign:hashed_url {lead}
Determine the hashed name of the target file with the storage backend.

## HashedFilesMixin.url_converter.converter#if:fragment {lead}
Restore the fragment that was stripped off earlier.

## HashedFilesMixin.url_converter.converter#return {lead}
Return the hashed version to the file

## HashedFilesMixin.post_process {doc}

        Post process the given OrderedDict of files (called from collectstatic).

        Processing is actually two separate operations:

        1. renaming files to include a hash of their content for cache-busting,
           and copying those files to the target storage.
        2. adjusting files which contain references to other files so they
           refer to the cache-busting filenames.

        If either of these are performed on a file, then that file is considered
        post-processed.
        

## HashedFilesMixin.post_process#if:dry_run {lead}
don't even dare to process the files if we're in dry run mode

## HashedFilesMixin.post_process#assign:hashed_files {lead}
where to store the new paths

## HashedFilesMixin.post_process#assign:adjustable_paths {lead}
build a list of adjustable files

## HashedFilesMixin.post_process.path_level {lead}
then sort the files by the directory level

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/assign:storage, path {lead}
use the original, local file, not the copied-but-unprocessed
file, which might be somewhere far away, like S3

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/assign:hashed_name {lead}
generate the hash with the original content, even for
adjustable files.

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/if:hasattr(original_file, 'seek') {lead}
then get the original's file content..

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths {lead}
..to apply each replacement pattern to the content

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths/assign:content_file {lead}
then save the processed result

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths/else/if:not hashed_file_exists {lead}
or handle the case in which neither processing nor
a change to the original file happened

## HashedFilesMixin.post_process#for:name in sorted(paths.keys(), key=path_level, reverse=True)/with:storage.open(path)/assign:hashed_files[self.hash_key(name)] {lead}
and then set the cache accordingly

## HashedFilesMixin.post_process#call:self.hashed_files.update {lead}
Finally store the processed paths

## HashedFilesMixin.stored_name#if:cache_name is None/assign:self.hashed_files[hash_key] {lead}
store the hashed name if there was a miss, e.g.
when the files are still processed

## ManifestFilesMixin.manifest_version {trail}
the manifest format standard

## _MappingCache {doc}

    A small dict-like wrapper for a given cache backend instance.
    

## CachedFilesMixin.__init__#try/except:InvalidCacheBackendError/assign:self.hashed_files {lead}
Use the default backend

## CachedStaticFilesStorage {doc}

    A static file system storage backend which also saves
    hashed copies of the files it saves.
    

## ManifestStaticFilesStorage {doc}

    A static file system storage backend which also saves
    hashed copies of the files it saves.
    
