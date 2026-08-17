---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Queue and SimpleQueue implementation for loky

authors: Thomas Moreau, Olivier Grisel

based on multiprocessing/queues.py (16/02/2017)
* Add some compatibility function for python2.7 and 3.3 and makes sure
  it uses the right synchronization primitive.
* Add some custom reducers for the Queues/SimpleQueue to tweak the
  pickling process. (overload Queue._feed/SimpleQueue.put)


## Queue.__init__#if:sys.version_info[:2] >= (3, 4)/else/if:maxsize <= 0/assign:maxsize {lead}
Can raise ImportError (see issues #3770 and #23400)

## Queue._ignore_epipe {lead}
For use by concurrent.futures

## Queue.__getstate__ {lead}
Use custom queue set/get state to be able to reduce the custom reducers

## Queue._start_thread {lead}
Overload _start_thread to correctly call our custom _feed

## Queue._start_thread#call:self._buffer.clear {lead}
Start thread which transfers data from buffer to pipe

## Queue._start_thread#assign:created_by_this_process {lead}
On process exit we will wait for data to be flushed to pipe.

However, if this process created the queue then all
processes which use the queue will be descendants of this
process.  Therefore waiting for the queue to be flushed
is pointless once all the child processes have been joined.

## Queue._close {lead}
Send sentinel to the thread queue object when garbage collected

## Queue._feed#decorator:staticmethod {lead}
Overload the _feed methods to use our custom pickling strategy.

## Queue._feed#while:1/try/try~2/while:1/assign:obj_ {lead}
serialize the data before acquiring the lock

## Queue._feed#while:1/try/try~2/while:1/del:obj, obj_ {lead}
Remove references early to avoid leaking memory

## Queue._feed#while:1/try/except:BaseException/if:util.is_exiting() {lead}
Since this runs in a daemon thread the resources it uses
may be become unusable while the process is cleaning up.
We ignore errors which happen after the process has
started to cleanup.

## Queue._on_queue_feeder_error {doc}

        Private API hook called when feeding data in the background thread
        raises an exception.  For overriding by concurrent.futures.
        

## Queue._after_fork {lead}
Compat for python2.7/3.3 that use _send instead of _send_bytes

## SimpleQueue.__init__#if:sys.version_info[:2] >= (3, 4)/else/if:ctx is None {lead}
Use the context to create the sync objects for python2.7/3.3

## SimpleQueue._reducers {lead}
Add possiblity to use custom reducers

## SimpleQueue.__getstate__ {lead}
Use custom queue set/get state to be able to reduce the custom reducers

## SimpleQueue.get {lead}
For python2.7/3.3, overload get to avoid creating deadlocks with
unpickling errors.

## SimpleQueue.get#return {lead}
unserialize the data after having released the lock

## SimpleQueue.put {lead}
Overload put to use our customizable reducer

## SimpleQueue.put#assign:obj {lead}
serialize the data before acquiring the lock

## SimpleQueue.put#if:self._wlock is None/call:self._writer.send_bytes {lead}
writes to a message oriented win32 pipe are atomic
