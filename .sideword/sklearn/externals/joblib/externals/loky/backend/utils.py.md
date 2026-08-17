---
style: plain
---

## _flag_current_thread_clean_exit {doc}
Put a ``_clean_exit`` flag on the current thread

## _recursive_terminate_with_psutil#for:child in children[::-1] {lead}
Kill the children in reverse order to avoid killing the parents before
the children in cases where there are more processes nested.

## _recursive_terminate_without_psutil {doc}
Terminate a process and its descendants.
    

## _recursive_terminate_without_psutil#try/except:OSError/call:process.terminate {lead}
In case we cannot introspect the children, we fall back to the
classic Process.terminate.

## _recursive_terminate {doc}
Recursively kill the descendants of a process before killing it.
    

## _recursive_terminate#if:sys.platform == "win32"/try {lead}
On windows, the taskkill function with option `/T` terminate a given
process pid and its children.

## _recursive_terminate#if:sys.platform == "win32"/try/except:subprocess.CalledProcessError/if:e.returncode not in [1, 128, 255] {lead}
In windows, taskkill return 1 for permission denied and 128, 255
for no process found.

## _recursive_terminate#if:sys.platform == "win32"/try/except:subprocess.CalledProcessError/if:e.returncode not in [1, 128, 255]/elif:e.returncode == 1/try {lead}
Try to kill the process without its descendants if taskkill
was denied permission. If this fails too, with an error
different from process not found, let the top level function
raise a warning and retry to kill the process.

## _recursive_terminate#if:sys.platform == "win32"/else/try~1/except:subprocess.CalledProcessError/if:e.returncode == 1 {lead}
`ps` returns 1 when no child process has been found

## _recursive_terminate#if:sys.platform == "win32"/else/assign:children_pids {lead}
Decode the result, split the cpid and remove the trailing line

## _recursive_terminate#if:sys.platform == "win32"/else/try~2/except:OSError/if:e.errno != errno.ESRCH {lead}
if OSError is raised with [Errno 3] no such process, the process
is already terminated, else, raise the error and let the top
level function raise a warning and retry to kill the process.

## get_exitcodes_terminated_worker {doc}
Return a formated string with the exitcodes of terminated workers.

    If necessary, wait (up to .25s) for the system to correctly set the
    exitcode of one terminated worker.
    

## get_exitcodes_terminated_worker#assign:exitcodes {lead}
Catch the exitcode of the terminated workers. There should at least be
one. If not, wait a bit for the system to correctly set the exitcode of
the terminated worker.

## _format_exitcodes {doc}
Format a list of exit code with names of the signals if possible

## _get_exitcode_name#if:sys.platform == "win32"/return {lead}
The exitcode are unreliable  on windows (see bpo-31863).
For this case, return UNKNOWN

## _get_exitcode_name#if:exitcode < 0/try/for:v, k in signal.__dict__.items() {lead}
construct an inverse lookup table

## _get_exitcode_name#if:exitcode < 0/elif:exitcode != 255/return {lead}
The exitcode are unreliable on forkserver were 255 is always returned
(see bpo-30589). For this case, return UNKNOWN
