---
style: plain
---

## _error_files {lead}
If an error is raised while importing a file, it's not placed in sys.modules.
This means that any future modifications aren't caught. Keep a list of these
file paths to allow watching them in the future.

## is_django_module {doc}
Return True if the given module is nested under Django.

## is_django_path {doc}
Return True if the given file path is nested under Django.

## check_errors.wrapper#try/except:Exception/if:getattr(ev, 'filename', None) is None/assign:filename {lead}
get the filename from the last item in the stack

## ensure_echo_on {doc}

    Ensure that echo mode is enabled. Some tools such as PDB disable
    it which causes usability issues after reload.
    

## iter_all_python_module_files#assign:keys {lead}
This is a hot path during reloading. Create a stable sorted list of
modules based on the module name and pass it to iter_modules_and_files().
This ensures cached results are returned in the usual case that modules
aren't loaded on the fly.

## iter_modules_and_files {doc}
Iterate through all modules needed to be watched.

## iter_modules_and_files#for:module in modules/if:not isinstance(module, ModuleType) {lead}
During debugging (with PyDev) the 'typing.io' and 'typing.re' objects
are added to sys.modules, however they are types not modules and so
cause issues here.

## iter_modules_and_files#for:module in modules/if:module.__name__ == '__main__'/if:hasattr(module, '__file__') {lead}
__main__ (usually manage.py) doesn't always have a __spec__ set.
Handle this by falling back to using __file__, resolved below.
See https://docs.python.org/reference/import.html#main-spec
__file__ may not exists, e.g. when running ipdb debugger.

## iter_modules_and_files#for:module in modules/if:spec.has_location {lead}
Modules could be loaded from places without a concrete location. If
this is the case, skip them.

## iter_modules_and_files#for:filename in itertools.chain(sys_file_paths, extra_files)/try/if:not path.exists()/continue {lead}
The module could have been removed, don't fail loudly if this
is the case.

## iter_modules_and_files#for:filename in itertools.chain(sys_file_paths, extra_files)/try/except:ValueError/call:logger.debug {lead}
Network filesystems may return null bytes in file paths.

## common_roots {doc}

    Return a tuple of common roots that are shared between the given paths.
    File system watchers operate on directories and aren't cheap to create.
    Try to find the minimum set of directories to watch that encompass all of
    the files that need to be watched.
    

## common_roots#assign:path_parts {lead}
Inspired from Werkzeug:
https://github.com/pallets/werkzeug/blob/7477be2853df70a022d9613e765581b9411c3c39/werkzeug/_reloader.py
Create a sorted list of the path components, longest first.

## common_roots#for:chunks in path_parts/for:chunk in chunks {lead}
Add each part of the path to the tree.

## common_roots#for:chunks in path_parts/call:node.clear {lead}
Clear the last leaf in the tree.

## common_roots._walk {lead}
Turn the tree into a list of Path instances.

## sys_path_directories {doc}

    Yield absolute directories from sys.path, ignoring entries that don't
    exist.
    

## sys_path_directories#for:path in sys.path/if:resolved_path.is_file() {lead}
If the path is a file (like a zip file), watch the parent directory.

## get_child_arguments {doc}

    Return the executable. This contains a workaround for Windows if the
    executable is reported to not have the .exe extension which can cause bugs
    on reloading.
    

## get_child_arguments#if:getattr(__main__, '__spec__', None) is not None {lead}
__spec__ is set when the server was started with the `-m` option,
see https://docs.python.org/3/reference/import.html#main-spec
__spec__ may not exist, e.g. when running in a Conda env.

## get_child_arguments#if:getattr(__main__, '__spec__', None) is not None/elif:not py_script.exists()/assign:exe_entrypoint {lead}
sys.argv[0] may not exist for several reasons on Windows.
It may exist with a .exe extension or have a -script.py suffix.

## get_child_arguments#if:getattr(__main__, '__spec__', None) is not None/elif:not py_script.exists()/if:exe_entrypoint.exists()/return {lead}
Should be executed directly, ignoring sys.executable.

## get_child_arguments#if:getattr(__main__, '__spec__', None) is not None/elif:not py_script.exists()/if:script_entrypoint.exists()/return {lead}
Should be executed as usual.

## BaseReloader.watched_files {doc}

        Yield all files that need to be watched, including module files and
        files within globs.
        

## BaseReloader.wait_for_apps_ready {doc}

        Wait until Django reports that the apps have been loaded. If the given
        thread has terminated before the apps are ready, then a SyntaxError or
        other non-recoverable error has been raised. In that case, stop waiting
        for the apps_ready event and continue processing.

        Return True if the thread is alive and the ready event has been
        triggered, or False if the thread is terminated while waiting for the
        event.
        

## BaseReloader.run#try {lead}
Prevent a race condition where URL modules aren't loaded when the
reloader starts by accessing the urlconf_module property.

## BaseReloader.run#try/except:Exception/pass {lead}
Loading the urlconf can result in errors during development.
If this occurs then swallow the error and continue.

## BaseReloader.tick {doc}

        This generator is called in a loop from run_loop. It's important that
        the method takes care of pausing or otherwise waiting for a period of
        time. This split between run_loop() and tick() is to improve the
        testability of the reloader implementations by decoupling the work they
        do from the loop.
        

## BaseReloader.should_stop#decorator:property {lead}
These are primarily used for testing.

## StatReloader.SLEEP_TIME {trail}
Check for changes once per second.

## StatReloader.snapshot_files#assign:seen_files {lead}
watched_files may produce duplicate paths if globs overlap.

## StatReloader.snapshot_files#for:file in self.watched_files()/try/except:OSError/continue {lead}
This is thrown when the file does not exist.

## WatchmanReloader._watch_root#if:not root.exists() {lead}
In practice this shouldn't occur, however, it's possible that a
directory that doesn't exist yet is being watched. If it's outside of
sys.path then this will end up a new root. How to handle this isn't
clear: Not adding the root will likely break when subscribing to the
changes, however, as this is currently an internal API,  no files
will be being watched outside of sys.path. Fixing this by checking
inside watch_glob() and watch_dir() is expensive, instead this could
could fall back to the StatReloader if this case is detected? For
now, watching its parent, if possible, is sufficient.

## WatchmanReloader._subscribe#assign:only_files_expression {lead}
Only receive notifications of files changing, filtering out other types
like special files: https://facebook.github.io/watchman/docs/type

## WatchmanReloader._watch_glob {doc}

        Watch a directory with a specific glob. If the directory doesn't yet
        exist, attempt to watch the parent directory and amend the patterns to
        include this. It's important this method isn't called more than one per
        directory when updating all subscriptions. Subsequent calls will
        overwrite the named subscription, so it must include all possible glob
        expressions.
        

## WatchmanReloader._update_watches#for:root in sorted(found_roots) {lead}
Setup initial roots for performance, shortest roots first.

## WatchmanReloader._update_watches#assign:sorted_files {lead}
Group sorted watched_files by their parent directory.

## WatchmanReloader._update_watches#for:directory, group in itertools.groupby(sorted_files, key=lambda p: p.parent)/call:self._subscribe_dir {lead}
These paths need to be relative to the parent directory.

## WatchmanReloader.update_watches#try/except:Exception/if:self.check_server_status(ex) {lead}
If the service is still available, raise the original exception.

## WatchmanReloader._check_subscription#for:result in subscription/assign:root_directory {lead}
When using watch-project, it's not simple to get the relative
directory without storing some specific state. Store the full
path to the directory in the subscription name, prefixed by its
type (glob, files).

## WatchmanReloader.tick#while:True/call:time.sleep {lead}
Protect against busy loops.

## WatchmanReloader.check_server_status {doc}
Return True if the server is available.

## WatchmanReloader.check_availability#try/except:Exception/raise:WatchmanUnavailable {lead}
The service is down?

## WatchmanReloader.check_availability#call:logger.debug {lead}
Watchman 4.9 includes multiple improvements to watching project
directories as well as case insensitive filesystems.

## get_reloader {doc}
Return the most suitable reloader for this environment.

## start_django#while:not reloader.should_stop/try/except:WatchmanUnavailable/assign:reloader {lead}
It's possible that the watchman service shuts down or otherwise
becomes unavailable. In that case, use the StatReloader.
