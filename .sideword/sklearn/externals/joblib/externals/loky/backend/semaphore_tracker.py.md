---
style: plain
---

## <module> {lead}
\##############################################################################
Server process to keep track of unlinked semaphores and clean them.

author: Thomas Moreau

adapted from multiprocessing/semaphore_tracker.py  (17/02/2017)
 * include custom spawnv_passfds to start the process
 * use custom unlink from our own SemLock implementation
 * add some VERBOSE logging


## <module>#import:os {lead}

On Unix we run a server process which keeps track of unlinked
semaphores. The server ignores SIGINT and SIGTERM and reads from a
pipe.  Every other process of the program has a copy of the writable
end of the pipe, so we get EOF when all other processes have exited.
Then the server process unlinks any remaining semaphore names.

This is important because the system only supports a limited number
of named semaphores, and they will not be automatically removed till
the next reboot.  Without this semaphore tracker process, "killall
python" would probably leave unlinked semaphores.


## SemaphoreTracker.ensure_running {doc}
Make sure that semaphore tracker process is running.

        This can be run from any process.  Usually a child process will use
        the semaphore created by its parent.

## SemaphoreTracker.ensure_running#with:self._lock/if:self._fd is not None/if:self._check_alive() {lead}
semaphore tracker was launched before, is it still running?

## SemaphoreTracker.ensure_running#with:self._lock/if:self._fd is not None/if:self._check_alive()/return {lead}
=> still alive

## SemaphoreTracker.ensure_running#with:self._lock/if:self._fd is not None/call:os.close {lead}
=> dead, launch it again

## SemaphoreTracker.ensure_running#with:self._lock/try~2/assign:exe {lead}
process will out live us, so no need to wait on pid

## SemaphoreTracker.ensure_running#with:self._lock/try~2/if:sys.version_info[:2] <= (3, 3) {lead}
In python 3.3, there is a bug which put `-RRRRR..` instead of
`-R` in args. Replace it to get the correct flags.
See https://github.com/python/cpython/blob/3.3/Lib/subprocess.py#L488

## SemaphoreTracker._check_alive {doc}
Check for the existence of the semaphore tracker process.

## SemaphoreTracker.register {doc}
Register name of semaphore with semaphore tracker.

## SemaphoreTracker.unregister {doc}
Unregister name of semaphore with semaphore tracker.

## SemaphoreTracker._send#if:len(name) > 512/raise:ValueError {lead}
posix guarantees that writes to a pipe of less than PIPE_BUF
bytes are atomic, and that PIPE_BUF >= 512

## main {doc}
Run semaphore tracker.

## main#call:signal.signal~1 {lead}
protect the process from ^C and "killall python" etc

## main#try/with:os.fdopen(fd, 'rb') {lead}
keep track of registered/unregistered semaphores

## main#try/finally/if:cache {lead}
all processes have terminated; cleanup any remaining semaphores

## main#try/finally/for:name in cache/try {lead}
For some reason the process which created and registered this
semaphore has failed to unregister it. Presumably it has died.
We therefore unlink it.

## spawnv_passfds {lead}

Start a program with only specified fds kept open

