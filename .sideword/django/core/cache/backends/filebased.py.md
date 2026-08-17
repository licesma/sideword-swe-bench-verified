---
style: plain
---

## <module> {doc}
File-based cache backend

## FileBasedCache.set#call:self._createdir {trail}
Cache dir can be deleted at any time.

## FileBasedCache.set#call:self._cull {trail}
make some room if necessary

## FileBasedCache._delete#try/except:FileNotFoundError/return {lead}
The file may have been removed by another process.

## FileBasedCache._cull {doc}

        Remove random cache entries if max_entries is reached at a ratio
        of num_entries / cull_frequency. A value of 0 for CULL_FREQUENCY means
        that the entire cache will be purged.
        

## FileBasedCache._cull#if:num_entries < self._max_entries/return {trail}
return early if no culling is required

## FileBasedCache._cull#if:self._cull_frequency == 0/return {trail}
Clear the cache when CULL_FREQUENCY = 0

## FileBasedCache._cull#assign:filelist~2 {lead}
Delete a random selection of entries

## FileBasedCache._createdir#assign:old_umask {lead}
Set the umask because os.makedirs() doesn't apply the "mode" argument
to intermediate-level directories.

## FileBasedCache._key_to_file {doc}

        Convert a key into a cache file path. Basically this is the
        root cache path joined with the md5sum of the key and a suffix.
        

## FileBasedCache.clear {doc}

        Remove all the cache files.
        

## FileBasedCache._is_expired {doc}

        Take an open cache file `f` and delete it if it's expired.
        

## FileBasedCache._is_expired#try/except:EOFError/assign:exp {trail}
An empty file is considered expired.

## FileBasedCache._is_expired#if:exp is not None and exp < time.time()/call:f.close {trail}
On Windows a file has to be closed before deleting

## FileBasedCache._list_cache_files {doc}

        Get a list of paths to all the cache files. These are all the files
        in the root cache dir that end on the cache_suffix.
        
