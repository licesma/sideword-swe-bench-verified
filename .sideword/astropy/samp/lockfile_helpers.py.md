---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:datetime {lead}
TODO: this file should be refactored to use a more thread-safe and
race-condition-safe lockfile mechanism.

## read_lockfile {doc}

    Read in the lockfile given by ``lockfilename`` into a dictionary.
    

## read_lockfile#assign:lockfiledict {lead}
lockfilename may be a local file or a remote URL, but
get_readable_fileobj takes care of this.

## create_lock_file#call:remove_garbage_lock_files {lead}
Remove lock-files of dead hubs

## create_lock_file#if:"SAMP_HUB" in os.environ {lead}
CHECK FOR SAMP_HUB ENVIRONMENT VARIABLE

## create_lock_file#if:"SAMP_HUB" in os.environ/if:os.environ["SAMP_HUB"].startswith("std-lockurl:") {lead}
For the time being I assume just the std profile supported.

## create_lock_file#if:"SAMP_HUB" in os.environ/else/if:lockfilename is None {lead}
If it is a fresh Hub instance

## create_lock_file#if:"SAMP_HUB" in os.environ/else/if:lockfilename is None/if:mode == 'single'/else/try {lead}
If missing create .samp-1 directory

## create_lock_file#if:"SAMP_HUB" in os.environ/else/if:lockfilename is None/if:mode == 'single'/else/try/except:OSError/pass {trail}
directory already exists

## get_main_running_hub {doc}

    Get either the hub given by the environment variable SAMP_HUB, or the one
    given by the lockfile .samp in the user home directory.
    

## get_main_running_hub#if:"SAMP_HUB" in os.environ {lead}
CHECK FOR SAMP_HUB ENVIRONMENT VARIABLE

## get_main_running_hub#if:"SAMP_HUB" in os.environ/if:os.environ["SAMP_HUB"].startswith("std-lockurl:") {lead}
For the time being I assume just the std profile supported.

## get_running_hubs {doc}

    Return a dictionary containing the lock-file contents of all the currently
    running hubs (single and/or multiple mode).

    The dictionary format is:

    ``{<lock-file>: {<token-name>: <token-string>, ...}, ...}``

    where ``{<lock-file>}`` is the lock-file name, ``{<token-name>}`` and
    ``{<token-string>}`` are the lock-file tokens (name and content).

    Returns
    -------
    running_hubs : dict
        Lock-file contents of all the currently running hubs.
    

## get_running_hubs#if:"SAMP_HUB" in os.environ {lead~1}
HUB SINGLE INSTANCE MODE

## get_running_hubs#if:"SAMP_HUB" in os.environ {lead~2}
CHECK FOR SAMP_HUB ENVIRONMENT VARIABLE

## get_running_hubs#if:"SAMP_HUB" in os.environ/if:os.environ["SAMP_HUB"].startswith("std-lockurl:") {lead}
For the time being I assume just the std profile supported.

## get_running_hubs#assign:lockfiledir~1 {lead}
HUB MULTIPLE INSTANCE MODE

## check_running_hub {doc}

    Test whether a hub identified by ``lockfilename`` is running or not.

    Parameters
    ----------
    lockfilename : str
        Lock-file name (path + file name) of the Hub to be tested.

    Returns
    -------
    is_running : bool
        Whether the hub is running
    hub_params : dict
        If the hub is running this contains the parameters from the lockfile
    

## check_running_hub#try {lead}
Check whether a lockfile already exists

## check_running_hub#if:"samp.hub.xmlrpc.url" in lockfiledict/try/except:xmlrpc.ProtocolError/assign:is_running {lead}
There is a protocol error (e.g. for authentication required),
but the server is alive

## remove_garbage_lock_files#assign:lockfilename~2 {lead}
HUB SINGLE INSTANCE MODE

## remove_garbage_lock_files#if:not hub_is_running/if:os.path.isfile(lockfilename) {lead}
If lockfilename belongs to a dead hub, then it is deleted

## remove_garbage_lock_files#assign:lockfiledir {lead}
HUB MULTIPLE INSTANCE MODE

## remove_garbage_lock_files#if:os.path.isdir(lockfiledir)/for:filename in os.listdir(lockfiledir)/if:filename.startswith('samp-hub')/if:not hub_is_running/if:os.path.isfile(lockfilename) {lead}
If lockfilename belongs to a dead hub, then it is deleted
