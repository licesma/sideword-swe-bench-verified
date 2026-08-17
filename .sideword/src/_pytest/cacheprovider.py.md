---
style: sphinx
---

## <module> {doc}

merged implementation of the cache provider

the name cache was not chosen to ensure pluggy automatically
ignores the external pytest-cache


## Cache.makedir {doc}
 return a directory path object with the given name.  If the
        directory does not yet exist, it will be created.  You can use it
        to manage files likes e. g. store/retrieve database
        dumps across test sessions.

        :param name: must be a string not containing a ``/`` separator.
             Make sure the name contains your plugin or application
             identifiers to prevent clashes with other cache users.
        

## Cache.get {doc}
 return cached value for the given key.  If no value
        was yet cached or the value cannot be read, the specified
        default is returned.

        :param key: must be a ``/`` separated value. Usually the first
             name is the name of your plugin or your application.
        :param default: must be provided in case of a cache-miss or
             invalid cache values.

        

## Cache.set {doc}
 save value for the given key.

        :param key: must be a ``/`` separated value. Usually the first
             name is the name of your plugin or your application.
        :param value: must be of any combination of basic
               python types, including nested types
               like e. g. lists of dictionaries.
        

## Cache._ensure_supporting_files {doc}
Create supporting files in the cache dir that are not really part of the cache.

## LFPlugin {doc}
 Plugin which implements the --lf (run last-failing) option 

## LFPlugin._skipped_files {trail}
count skipped files during collection due to --lf

## LFPlugin.last_failed_paths {doc}
Returns a set with all Paths()s of the previously failed nodeids (cached).
        

## LFPlugin.pytest_ignore_collect {doc}

        Ignore this file path if we are in --lf mode and it is not in the list of
        previously failed files.
        

## LFPlugin.pytest_collection_modifyitems#if:self.lastfailed/if:not previously_failed/assign:self._report_status {lead}
Running a subset of all tests with recorded failures
only outside of it.

## LFPlugin.pytest_collection_modifyitems#if:self.lastfailed/if:not previously_failed/else/if:self.config.getoption("lf")/else {trail}
--failedfirst

## NFPlugin {doc}
 Plugin which implements the --nf (run new-first) option 

## cache {doc}

    Return a cache object that can persist state between testing sessions.

    cache.get(key, default)
    cache.set(key, value)

    Keys must be a ``/`` separated value, where the first part is usually the
    name of your plugin or application to avoid clashes with other cache users.

    Values can be any object handled by the json stdlib module.
    

## pytest_report_header {doc}
Display cachedir with --cache-show and if non-default.

## pytest_report_header#if:config.option.verbose > 0 or config.getini("cache_dir") != ".pytest_cache"/assign:cachedir {post}
TODO: evaluate generating upward relative paths
starting with .., ../.. if sensible

## cacheshow#if:ddir.is_dir()/for:p in contents/if:p.is_file() {lead}
if p.check(dir=1):
   print("%s/" % p.relto(basedir))
