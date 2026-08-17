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
        

## HashedFilesMixin.hashed_name#assign:parsed_name {lead}
`filename` is the name of file to hash if `content` isn't given.
`name` is the base name to construct the new hashed filename from.

## HashedFilesMixin.hashed_name#if:opened/try/except:OSError/return {lead}
Handle directory paths and fragments

## HashedFilesMixin.hashed_name#if:'?#' in name and not unparsed_name[3] {lead}
Special casing for a @font-face hack, like url(myfont.eot?#iefix")
http://www.fontspring.com/blog/the-new-bulletproof-font-face-syntax

## HashedFilesMixin._url {doc}

        Return the non-hashed URL in DEBUG mode.
        

## HashedFilesMixin._url#if:settings.DEBUG and not force/else/if:urlsplit(clean_name).path.endswith('/') {trail}
don't hash paths

## HashedFilesMixin._url#assign:query_fragment {lead}
Special casing for a @font-face hack, like url(myfont.eot?#iefix")
http://www.fontspring.com/blog/the-new-bulletproof-font-face-syntax

## HashedFilesMixin._url#assign:query_fragment {trail}
[sic!]

## HashedFilesMixin.url {doc}

        Return the non-hashed URL in DEBUG mode.
        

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

## HashedFilesMixin.url_converter.converter#assign:matches['url'] {lead}
Return the hashed version to the file

## HashedFilesMixin.post_process {doc}

        Post process the given dictionary of files (called from collectstatic).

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

## HashedFilesMixin.post_process#assign:processed_adjustable_paths {lead}
Adjustable files to yield at end, keyed by the original path.

## HashedFilesMixin.post_process#for:name, hashed_name, processed, _ in self._post_process(paths, adjustable_paths, hashed_files) {lead}
Do a single pass first. Post-process all files once, yielding not
adjustable files and exceptions, and collecting adjustable files.

## HashedFilesMixin.post_process#for:i in range(self.max_post_process_passes)/for:name, hashed_name, processed, subst in self._post_process(paths, adjustable_paths, hashed_files)/assign:processed_adjustable_paths[name] {lead}
Overwrite since hashed_name may be newer.

## HashedFilesMixin.post_process#call:self.hashed_files.update {lead}
Store the processed paths

## HashedFilesMixin.post_process#yield {lead}
Yield adjustable files with final, hashed name.

## HashedFilesMixin._post_process.path_level {lead}
Sort the files by directory level

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/assign:storage, path {lead}
use the original, local file, not the copied-but-unprocessed
file, which might be somewhere far away, like S3

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:hash_key not in hashed_files {lead}
generate the hash with the original content, even for
adjustable files.

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:hasattr(original_file, 'seek') {lead}
then get the original's file content..

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths {lead}
..to apply each replacement pattern to the content

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths/assign:content_file {lead}
then save the processed result

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths/if:self.keep_intermediate_files/call:self._save {lead}
Save intermediate file for reference

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:name in adjustable_paths/if:old_hashed_name == hashed_name {lead}
If the file hash stayed the same, this file didn't change

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/if:not processed/if:not hashed_file_exists {lead}
or handle the case in which neither processing nor
a change to the original file happened

## HashedFilesMixin._post_process#for:name in sorted(paths, key=path_level, reverse=True)/with:storage.open(path)/assign:hashed_files[hash_key] {lead}
and then set the cache accordingly

## HashedFilesMixin._stored_name#assign:name {lead}
Normalize the path to avoid multiple names for the same file like
../foo/bar.css and ../foo/../foo/bar.css which normalize to the same
path.

## HashedFilesMixin.stored_name#assign:intermediate_name {lead}
No cached name found, recalculate it from the files.

## HashedFilesMixin.stored_name#for:i in range(self.max_post_process_passes + 1)/if:intermediate_name == cache_name/assign:self.hashed_files[hash_key] {lead}
Store the hashed name if there was a miss.

## HashedFilesMixin.stored_name#for:i in range(self.max_post_process_passes + 1)/if:intermediate_name == cache_name/else/assign:intermediate_name {lead}
Move on to the next intermediate file.

## HashedFilesMixin.stored_name#raise:ValueError {lead}
If the cache name can't be determined after the max number of passes,
the intermediate files on disk may be corrupt; avoid an infinite loop.

## ManifestFilesMixin.manifest_version {trail}
the manifest format standard

## ManifestFilesMixin.stored_name#if:'?#' in name and not unparsed_name[3] {lead}
Special casing for a @font-face hack, like url(myfont.eot?#iefix")
http://www.fontspring.com/blog/the-new-bulletproof-font-face-syntax

## ManifestStaticFilesStorage {doc}

    A static file system storage backend which also saves
    hashed copies of the files it saves.
    
