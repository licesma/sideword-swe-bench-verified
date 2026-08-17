---
style: sphinx
---

## <module> {doc}
Implementation of the cache provider.

## <module>#import:json {lead}
This plugin was not named "cache" to avoid conflicts with the external
pytest-cache version.

## Cache._CACHE_PREFIX_DIRS {lead}
Sub-directory under cache-dir for directories created by `mkdir()`.

## Cache._CACHE_PREFIX_VALUES {lead}
Sub-directory under cache-dir for values created by `set()`.

## Cache.for_config {doc}
Create the Cache instance for a Config.

        :meta private:
        

## Cache.clear_cache {doc}
Clear the sub-directories used to hold cached directories and values.

        :meta private:
        

## Cache.cache_dir_from_config {doc}
Get the path to the cache directory for a Config.

        :meta private:
        

## Cache.warn {doc}
Issue a cache warning.

        :meta private:
        

## Cache.mkdir {doc}
Return a directory path object with the given name.

        If the directory does not yet exist, it will be created. You can use
        it to manage files to e.g. store/retrieve database dumps across test
        sessions.

        .. versionadded:: 7.0

        :param name:
            Must be a string not containing a ``/`` separator.
            Make sure the name contains your plugin or application
            identifiers to prevent clashes with other cache users.
        

## Cache.get {doc}
Return the cached value for the given key.

        If no value was yet cached or the value cannot be read, the specified
        default is returned.

        :param key:
            Must be a ``/`` separated value. Usually the first
            name is the name of your plugin or your application.
        :param default:
            The value to return in case of a cache-miss or invalid cache value.
        

## Cache.set {doc}
Save value for the given key.

        :param key:
            Must be a ``/`` separated value. Usually the first
            name is the name of your plugin or your application.
        :param value:
            Must be of any combination of basic python types,
            including nested types like lists of dictionaries.
        

## Cache._ensure_supporting_files {doc}
Create supporting files in the cache dir that are not really part of the cache.

## LFPluginCollWrapper.pytest_make_collect_report#if:isinstance(collector, Session)/assign:lf_paths {lead}
Sort any lf-paths to the beginning.

## LFPluginCollWrapper.pytest_make_collect_report#if:isinstance(collector, Session)/assign:res.result/arg:key {lead}
use stable sort to priorize last failed

## LFPluginCollWrapper.pytest_make_collect_report#if:isinstance(collector, Session)/elif:isinstance(collector, Module)/if:collector.path in self.lfplugin._last_failed_paths/if:not self._collected_at_least_one_failure {lead}
Only filter with known failures.

## LFPluginCollWrapper.pytest_make_collect_report#if:isinstance(collector, Session)/elif:isinstance(collector, Module)/if:collector.path in self.lfplugin._last_failed_paths/assign:result[:] {lead~1}
Include any passed arguments (not trivial to filter).

## LFPluginCollWrapper.pytest_make_collect_report#if:isinstance(collector, Session)/elif:isinstance(collector, Module)/if:collector.path in self.lfplugin._last_failed_paths/assign:result[:] {lead~2}
Keep all sub-collectors.

## LFPluginCollSkipfiles.pytest_make_collect_report#if:isinstance(collector, Module) and not isinstance(collector, Package) {lead}
Packages are Modules, but _last_failed_paths only contains
test-bearing paths and doesn't try to include the paths of their
packages, so don't filter them.

## LFPlugin {doc}
Plugin which implements the --lf (run last-failing) option.

## LFPlugin._skipped_files {trail}
count skipped files during collection due to --lf

## LFPlugin.get_last_failed_paths {doc}
Return a set with all Paths()s of the previously failed nodeids.

## LFPlugin.pytest_collection_modifyitems#if:self.lastfailed/if:not previously_failed/assign:self._report_status {lead}
Running a subset of all tests with recorded failures
only outside of it.

## LFPlugin.pytest_collection_modifyitems#if:self.lastfailed/if:not previously_failed/else/if:self.config.getoption("lf")/else {trail}
--failedfirst

## NFPlugin {doc}
Plugin which implements the --nf (run new-first) option.

## cache {doc}
Return a cache object that can persist state between testing sessions.

    cache.get(key, default)
    cache.set(key, value)

    Keys must be ``/`` separated strings, where the first part is usually the
    name of your plugin or application to avoid clashes with other cache users.

    Values can be any object handled by the json stdlib module.
    

## pytest_report_header {doc}
Display cachedir with --cache-show and if non-default.

## pytest_report_header#if:config.option.verbose > 0 or config.getini("cache_dir") != ".pytest_cache"/assign:cachedir {post}
TODO: evaluate generating upward relative paths
starting with .., ../.. if sensible

## cacheshow#if:ddir.is_dir()/for:p in contents/if:p.is_file() {lead}
if p.is_dir():
   print("%s/" % p.relative_to(basedir))
