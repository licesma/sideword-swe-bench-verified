---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Prepares and processes the data to setup the new process environment

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/spawn.py (17/02/2017)
 * Improve logging data


## get_preparation_data {doc}

    Return info about parent needed by child to unpickle process object
    

## get_preparation_data#if:sys.platform != "win32"/import:. {lead}
Pass the semaphore_tracker pid to avoid re-spawning it in every child

## get_preparation_data#if:init_main_module {lead}
Figure out whether to initialise main in the subprocess as a module
or through direct execution (or to leave it alone entirely)

## get_preparation_data#if:init_main_module/if:main_mod_name is not None/elif:sys.platform != 'win32' or (not WINEXE and not WINSERVICE)/if:main_path is not None/assign:d['main_path'] {lead}
Compat for python2.7

## old_main_modules {lead}

Prepare current process


## prepare {doc}

    Try to get current process ready to unpickle process object
    

## _fixup_main_from_name {lead}
Multiprocessing module helpers to fix up the main module in
spawned subprocesses

## _fixup_main_from_name#assign:current_main {lead}
__main__.py files for packages, directories, zip archives, etc, run
their "main only" code unconditionally, so we don't even try to
populate anything in __main__, nor do we make any changes to
__main__ attributes

## _fixup_main_from_name#if:getattr(current_main.__spec__, "name", None) == mod_name {lead}
If this process was forked, __main__ may already be populated

## _fixup_main_from_name#call:old_main_modules.append {lead}
Otherwise, __main__ may contain some non-main code where we need to
support unpickling it properly. We rerun it as __mp_main__ and make
the normal __main__ an alias to that

## _fixup_main_from_path#assign:current_main {lead}
If this process was forked, __main__ may already be populated

## _fixup_main_from_path#assign:main_name {lead}
Unfortunately, the main ipython launch script historically had no
"if __name__ == '__main__'" guard, so we work around that
by treating it like a __main__.py file
See https://github.com/ipython/ipython/issues/4698

## _fixup_main_from_path#if:getattr(current_main, '__file__', None) == main_path {lead}
Otherwise, if __file__ already has the setting we expect,
there's nothing more to do

## _fixup_main_from_path#call:old_main_modules.append {lead}
If the parent process has sent a path through rather than a module
name we assume it is an executable script that may contain
non-main code that needs to be executed

## import_main_path {doc}

    Set sys.modules['__main__'] to module at main_path
    
