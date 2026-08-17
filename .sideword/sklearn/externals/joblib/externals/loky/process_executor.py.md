---
style: google
---

## <module> {lead}
\##############################################################################
Re-implementation of the ProcessPoolExecutor more robust to faults

author: Thomas Moreau and Olivier Grisel

adapted from concurrent/futures/process_pool_executor.py (17/02/2017)
 * Backport for python2.7/3.3,
 * Add an extra management thread to detect queue_management_thread failures,
 * Improve the shutdown process to avoid deadlocks,
 * Add timeout for workers,
 * More robust pickling process.

Copyright 2009 Brian Quinlan. All Rights Reserved.
Licensed to PSF under a Contributor Agreement.

## <module> {doc}
Implements ProcessPoolExecutor.

The follow diagram and text describe the data-flow through the system:

|======================= In-process =====================|== Out-of-process ==|

+----------+     +----------+       +--------+     +-----------+    +---------+
|          |  => | Work Ids |       |        |     | Call Q    |    | Process |
|          |     +----------+       |        |     +-----------+    |  Pool   |
|          |     | ...      |       |        |     | ...       |    +---------+
|          |     | 6        |    => |        |  => | 5, call() | => |         |
|          |     | 7        |       |        |     | ...       |    |         |
| Process  |     | ...      |       | Local  |     +-----------+    | Process |
|  Pool    |     +----------+       | Worker |                      |  #1..n  |
| Executor |                        | Thread |                      |         |
|          |     +----------- +     |        |     +-----------+    |         |
|          | <=> | Work Items | <=> |        | <=  | Result Q  | <= |         |
|          |     +------------+     |        |     +-----------+    |         |
|          |     | 6: call()  |     |        |     | ...       |    |         |
|          |     |    future  |     +--------+     | 4, result |    |         |
|          |     | ...        |                    | 3, except |    |         |
+----------+     +------------+                    +-----------+    +---------+

Executor.submit() called:
- creates a uniquely numbered _WorkItem and adds it to the "Work Items" dict
- adds the id of the _WorkItem to the "Work Ids" queue

Local worker thread:
- reads work ids from the "Work Ids" queue and looks up the corresponding
  WorkItem from the "Work Items" dict: if the work item has been cancelled then
  it is simply removed from the dict, otherwise it is repackaged as a
  _CallItem and put in the "Call Q". New _CallItems are put in the "Call Q"
  until "Call Q" is full. NOTE: the size of the "Call Q" is kept small because
  calls placed in the "Call Q" can no longer be cancelled with Future.cancel().
- reads _ResultItems from "Result Q", updates the future stored in the
  "Work Items" dict and deletes the dict entry

Process #1..n:
- reads _CallItems from "Call Q", executes the calls, and puts the resulting
  _ResultItems in "Result Q"


## <module>#if:sys.version_info[0] == 2 {lead}
Compatibility for python2.7

## _threads_wakeups {lead}
Workers are created as daemon threads and processes. This is done to allow
the interpreter to exit when there are still idle processes in a
ProcessPoolExecutor's process pool (i.e. shutdown() was not called). However,
allowing workers to die with the interpreter has two undesirable properties:
  - The workers would still be running during interpreter shutdown,
    meaning that they would fail in unpredictable ways.
  - The workers could be killed while evaluating a work item, which could
    be bad if the callable being evaluated has external side-effects e.g.
    writing to a file.

To work around this problem, an exit handler is installed which tells the
workers to exit when their work queues are empty and then waits until the
threads/processes finish.

## MAX_DEPTH {lead}
Mechanism to prevent infinite process spawning. When a worker of a
ProcessPoolExecutor nested in MAX_DEPTH Executor tries to create a new
Executor, a LokyRecursionError is raised

## _MEMORY_LEAK_CHECK_DELAY {lead}
Minimum time interval between two consecutive memory leak protection checks.

## _MAX_MEMORY_LEAK_SIZE {lead}
Number of bytes of memory usage allowed over the reference process size.

## _ThreadWakeup.wakeup#if:sys.platform == "win32" and sys.version_info[:2] < (3, 4)/call:self._writer.send_bytes {lead}
Compat for python2.7 on windows, where poll return false for
b"" messages. Use the slightly larger message b"0".

## _ExecutorFlags {doc}
necessary references to maintain executor states without preventing gc

    It permits to keep the information needed by queue_management_thread
    and crash_detection_thread to maintain the pool without preventing the
    garbage collection of unreferenced executors.
    

## process_pool_executor_at_exit {lead}
Module variable to register the at_exit call

## EXTRA_QUEUED_CALLS {lead}
Controls how many more calls than processes will be queued in the call queue.
A smaller number will mean that processes spend more time idle waiting for
work while a larger number will make Future.cancel() succeed less frequently
(Futures in the call queue cannot be cancelled).

## _RemoteTraceback {doc}
Embed stringification of remote traceback in local traceback
    

## _CallItem.loky_pickler {lead}
Store the current loky_pickler so it is correctly set in the worker

## _SafeQueue {doc}
Safe Queue set exception to the future object linked to a job

## _SafeQueue._on_queue_feeder_error#if:isinstance(obj, _CallItem)/if:isinstance(e, struct.error) {lead}
format traceback only works on python3

## _SafeQueue._on_queue_feeder_error#if:isinstance(obj, _CallItem)/if:work_item is not None {lead}
work_item can be None if another process terminated. In this
case, the queue_manager_thread fails all work_items with
BrokenProcessPool

## _get_chunks {doc}
Iterates over zip()ed iterables in chunks. 

## _process_chunk {doc}
Processes a chunk of an iterable passed to map.

    Runs the function passed to map() on a chunk of the
    iterable passed to map.

    This function is run in a separate process.

    

## _sendback_result {doc}
Safely send back the given result or exception

## _process_worker {doc}
Evaluates calls from call_queue and places the results in result_queue.

    This worker is run in a separate process.

    Args:
        call_queue: A ctx.Queue of _CallItems that will be read and
            evaluated by the worker.
        result_queue: A ctx.Queue of _ResultItems that will written
            to by the worker.
        initializer: A callable initializer, or None
        initargs: A tuple of args for the initializer
        process_management_lock: A ctx.Lock avoiding worker timeout while some
            workers are being spawned.
        timeout: maximum time to wait for a new item in the call_queue. If that
            time is expired, the worker will shutdown.
        worker_exit_lock: Lock to avoid flagging the executor as broken on
            workers timeout.
        current_depth: Nested parallelism level, to avoid infinite spawning.
    

## _process_worker#if:initializer is not None/try/except:BaseException/return {lead}
The parent will notice that the process stopped and
mark the pool broken

## _process_worker#global:_CURRENT_DEPTH {lead}
set the global _CURRENT_DEPTH mechanism to limit recursive call

## _process_worker#while:True/try~1/except:BaseException/try/except:BaseException/call:print {lead}
If we cannot format correctly the exception, at least print
the traceback.

## _process_worker#while:True/if:call_item is None/call:result_queue.put {lead}
Notify queue management thread about clean worker shutdown

## _process_worker#while:True/del:call_item {lead}
Free the resource as soon as possible, to avoid holding onto
open files or shared memory that is not needed anymore

## _process_worker#while:True/if:_USE_PSUTIL/if:_process_reference_size is None/assign:_process_reference_size {lead}
Make reference measurement after the first call

## _process_worker#while:True/if:_USE_PSUTIL/if:time() - _last_memory_leak_check > _MEMORY_LEAK_CHECK_DELAY/if:mem_usage - _process_reference_size < _MAX_MEMORY_LEAK_SIZE~1/continue {lead}
Memory usage stays within bounds: everything is fine.

## _process_worker#while:True/if:_USE_PSUTIL/if:time() - _last_memory_leak_check > _MEMORY_LEAK_CHECK_DELAY/assign:mem_usage~2 {lead}
Check again memory usage; this time take the measurement
after a forced garbage collection to break any reference
cycles.

## _process_worker#while:True/if:_USE_PSUTIL/if:time() - _last_memory_leak_check > _MEMORY_LEAK_CHECK_DELAY/if:mem_usage - _process_reference_size < _MAX_MEMORY_LEAK_SIZE~2/continue {lead}
The GC managed to free the memory: everything is fine.

## _process_worker#while:True/if:_USE_PSUTIL/if:time() - _last_memory_leak_check > _MEMORY_LEAK_CHECK_DELAY/call:mp.util.info {lead}
The process is leaking memory: let the master process
know that we need to start a new worker.

## _process_worker#while:True/if:_USE_PSUTIL/else/if:(_last_memory_leak_check is None) or (time() - _last_memory_leak_check > _MEMORY_LEAK_CHECK_DELAY) {lead}
if psutil is not installed, trigger gc.collect events
regularly to limit potential memory leaks due to reference cycles

## _add_call_item_to_queue {doc}
Fills call_queue with _WorkItems from pending_work_items.

    This function never blocks.

    Args:
        pending_work_items: A dict mapping work ids to _WorkItems e.g.
            {5: <_WorkItem...>, 6: <_WorkItem...>, ...}
        work_ids: A queue.Queue of work ids e.g. Queue([5, 6, ...]). Work ids
            are consumed and the corresponding _WorkItems from
            pending_work_items are transformed into _CallItems and put in
            call_queue.
        call_queue: A ctx.Queue that will be filled with _CallItems
            derived from _WorkItems.
    

## _queue_management_worker {doc}
Manages the communication between this process and the worker processes.

    This function is run in a local thread.

    Args:
        executor_reference: A weakref.ref to the ProcessPoolExecutor that owns
            this thread. Used to determine if the ProcessPoolExecutor has been
            garbage collected and that this function can exit.
        executor_flags: A ExecutorFlags holding internal states of the
            ProcessPoolExecutor. It permits to know if the executor is broken
            even the object has been gc.
        process: A list of the ctx.Process instances used as
            workers.
        pending_work_items: A dict mapping work ids to _WorkItems e.g.
            {5: <_WorkItem...>, 6: <_WorkItem...>, ...}
        work_ids_queue: A queue.Queue of work ids e.g. Queue([5, 6, ...]).
        call_queue: A ctx.Queue that will be filled with _CallItems
            derived from _WorkItems for processing by the process workers.
        result_queue: A ctx.SimpleQueue of _ResultItems generated by the
            process workers.
        thread_wakeup: A _ThreadWakeup to allow waking up the
            queue_manager_thread from the main Thread and avoid deadlocks
            caused by permanently locked queues.
    

## _queue_management_worker.is_shutting_down#return {lead}
No more work items can be added if:
  - The interpreter is shutting down OR
  - The executor that own this worker is not broken AND
       * The executor that owns this worker has been collected OR
       * The executor that owns this worker has been shutdown.
If the executor is broken, it should be detected in the next loop.

## _queue_management_worker.shutdown_all_workers#with:processes_management_lock {lead}
Create a list to avoid RuntimeError due to concurrent modification of
processes. nb_children_alive is thus an upper bound. Also release the
processes' _worker_exit_lock to accelerate the shutdown procedure, as
there is no need for hand-shake here.

## _queue_management_worker.shutdown_all_workers#while:n_sentinels_sent < n_children_to_stop and n_children_alive > 0 {lead}
Send the right number of sentinels, to make sure all children are
properly terminated.

## _queue_management_worker.shutdown_all_workers#call:mp.util.debug~2 {lead}
Release the queue's resources as soon as possible. Flag the feeder
thread for clean exit to avoid having the crash detection thread flag
the Executor as broken during the shutdown. This is safe as either:
 * We don't need to communicate with the workers anymore
 * There is nothing left in the Queue buffer except None sentinels

## _queue_management_worker.shutdown_all_workers#while:processes {lead}
If .join() is not called on the created processes then
some ctx.Queue methods may deadlock on Mac OS X.

## _queue_management_worker#while:True/assign:worker_sentinels {lead}
Wait for a result to be ready in the result_queue while checking
that all worker processes are still running, or for a wake up
signal send. The wake up signals come either from new tasks being
submitted, from the executor being shutdown/gc-ed, or from the
shutdown of the python interpreter.

## _queue_management_worker#while:True/if:broken is not None/if:issubclass(exc_type, TerminatedWorkerError) and (sys.platform != "win32")/assign:msg {lead}
In Windows, introspecting terminated workers exitcodes seems
unstable, therefore they are not appended in the exception
message.

## _queue_management_worker#while:True/if:broken is not None/call:executor_flags.flag_as_broken {lead}
Mark the process pool broken so that submits fail right now.

## _queue_management_worker#while:True/if:broken is not None/for:work_id, work_item in pending_work_items.items() {lead}
All futures in flight must be marked failed

## _queue_management_worker#while:True/if:broken is not None/for:work_id, work_item in pending_work_items.items()/del:work_item {lead}
Delete references to object. See issue16284

## _queue_management_worker#while:True/if:broken is not None/while:processes {lead}
Terminate remaining workers forcibly: the queues or their
locks may be in a dirty state and block forever.

## _queue_management_worker#while:True/if:isinstance(result_item, int)/with:processes_management_lock {lead}
Clean shutdown of a worker using its PID, either on request
by the executor.shutdown method or by the timeout of the worker
itself: we should not mark the executor as broken.

## _queue_management_worker#while:True/if:isinstance(result_item, int)/if:p is not None {lead}
p can be None is the executor is concurrently shutting down.

## _queue_management_worker#while:True/if:isinstance(result_item, int)/assign:n_pending {lead}
Make sure the executor have the right number of worker, even if a
worker timeout while some jobs were submitted. If some work is
pending or there is less processes than running items, we need to
start a new Process and raise a warning.

## _queue_management_worker#while:True/if:isinstance(result_item, int)/elif:result_item is not None/if:work_item is not None {lead}
work_item can be None if another process terminated

## _queue_management_worker#while:True/if:isinstance(result_item, int)/elif:result_item is not None/if:work_item is not None/del:work_item {lead}
Delete references to object. See issue16284

## _queue_management_worker#while:True/if:isinstance(result_item, int)/elif:result_item is not None/del:result_item {lead}
Delete reference to result_item

## _queue_management_worker#while:True/assign:executor~1 {lead}
Check whether we should start shutting down.

## _queue_management_worker#while:True/if:is_shutting_down() {lead}
No more work items can be added if:
  - The interpreter is shutting down OR
  - The executor that owns this worker has been collected OR
  - The executor that owns this worker has been shutdown.

## _queue_management_worker#while:True/if:is_shutting_down()/with:executor_flags.shutdown_lock {lead}
bpo-33097: Make sure that the executor is flagged as shutting
down even if it is shutdown by the interpreter exiting.

## _queue_management_worker#while:True/if:is_shutting_down()/if:executor_flags.kill_workers/while:processes {lead}
Terminate remaining workers forcibly: the queues or their
locks may be in a dirty state and block forever.

## _queue_management_worker#while:True/if:is_shutting_down()/if:not pending_work_items {lead}
Since no new work items can be added, it is safe to shutdown
this thread if there are no pending work items.

## _check_system_limits#try/except:(AttributeError, ValueError)/return {lead}
sysconf not available or setting not available

## _check_system_limits#if:nsems_max == -1/return {lead}
undetermined limit, assume that limit is determined
by available memory only

## _check_system_limits#if:nsems_max >= 256/return {lead}
minimum number of semaphores available
according to POSIX

## _chain_from_iterable_of_lists {doc}

    Specialized implementation of itertools.chain.from_iterable.
    Each item in *iterable* should be a list.  This function is
    careful not to keep references to yielded objects.
    

## _check_max_depth#global:_CURRENT_DEPTH {lead}
Limit the maxmal recursion level

## LokyRecursionError {doc}
Raised when a process try to spawn too many levels of nested processes.
    

## BrokenProcessPool {doc}

    Raised when the executor is broken while a future was in the running state.
    The cause can an error raised when unpickling the task in the worker
    process or when unpickling the result value in the parent process. It can
    also be caused by a worker process being terminated unexpectedly.
    

## TerminatedWorkerError {doc}

    Raised when a process in a ProcessPoolExecutor terminated abruptly
    while a future was in the running state.
    

## BrokenExecutor {lead}
Alias for backward compat (for code written for loky 1.1.4 and earlier). Do
not use in new code.

## ShutdownExecutorError {doc}

    Raised when a ProcessPoolExecutor is shutdown while a future was in the
    running or pending state.
    

## ProcessPoolExecutor.__init__ {doc}
Initializes a new ProcessPoolExecutor instance.

        Args:
            max_workers: int, optional (default: cpu_count())
                The maximum number of processes that can be used to execute the
                given calls. If None or not given then as many worker processes
                will be created as the number of CPUs the current process
                can use.
            job_reducers, result_reducers: dict(type: reducer_func)
                Custom reducer for pickling the jobs and the results from the
                Executor. If only `job_reducers` is provided, `result_reducer`
                will use the same reducers
            timeout: int, optional (default: None)
                Idle workers exit after timeout seconds. If a new job is
                submitted after the timeout, the executor will start enough
                new Python processes to make sure the pool of workers is full.
            context: A multiprocessing context to launch the workers. This
                object should provide SimpleQueue, Queue and Process.
            initializer: An callable used to initialize worker processes.
            initargs: A tuple of arguments to pass to the initializer.
        

## ProcessPoolExecutor._timeout {lead}
Timeout

## ProcessPoolExecutor._processes {lead}
Internal variables of the ProcessPoolExecutor

## ProcessPoolExecutor._queue_management_thread_wakeup {lead}
_ThreadWakeup is a communication channel used to interrupt the wait
of the main loop of queue_manager_thread from another thread (e.g.
when calling executor.submit or executor.shutdown). We do not use the
_result_queue to send the wakeup signal to the queue_manager_thread
as it could result in a deadlock if a worker process dies with the
_result_queue write lock still acquired.

## ProcessPoolExecutor._flags {lead}
Flag to hold the state of the Executor. This permits to introspect
the Executor state even once it has been garbage collected.

## ProcessPoolExecutor.__init__#call:self._setup_queues {lead}
Finally setup the queues for interprocess communication

## ProcessPoolExecutor._setup_queues#if:queue_size is None {lead}
Make the call queue slightly larger than the number of processes to
prevent the worker processes from idling. But don't make it too big
because futures in the call queue cannot be cancelled.

## ProcessPoolExecutor._setup_queues#assign:self._call_queue._ignore_epipe {lead}
Killed worker processes can produce spurious "broken pipe"
tracebacks in the queue's own worker thread. But we detect killed
processes anyway, so silence the tracebacks.

## ProcessPoolExecutor._start_queue_management_thread.weakref_cb {lead}
When the executor gets garbarge collected, the weakref callback
will wake up the queue management thread so that it can terminate
if there is no pending work item.

## ProcessPoolExecutor._start_queue_management_thread#if:self._queue_management_thread is None/assign:self._queue_management_thread {lead}
Start the processes so that their sentinels are known.

## ProcessPoolExecutor._start_queue_management_thread#if:self._queue_management_thread is None/assign:_threads_wakeups[self._queue_management_thread] {lead}
register this executor in a mechanism that ensures it will wakeup
when the interpreter is exiting.

## ProcessPoolExecutor._start_queue_management_thread#if:self._queue_management_thread is None/if:process_pool_executor_at_exit is None/assign:process_pool_executor_at_exit {lead}
Ensure that the _python_exit function will be called before
the multiprocessing.Queue._close finalizers which have an
exitpriority of 10.

## ProcessPoolExecutor._ensure_executor_running {doc}
ensures all workers and management thread are running
        

## ProcessPoolExecutor.submit#with:self._flags.shutdown_lock/if:_global_shutdown {lead}
Cannot submit a new calls once the interpreter is shutting down.
This check avoids spawning new processes at exit.

## ProcessPoolExecutor.submit#with:self._flags.shutdown_lock/call:self._queue_management_thread_wakeup.wakeup {lead}
Wake up queue management thread

## ProcessPoolExecutor.map {doc}
Returns an iterator equivalent to map(fn, iter).

        Args:
            fn: A callable that will take as many arguments as there are
                passed iterables.
            timeout: The maximum number of seconds to wait. If None, then there
                is no limit on the wait time.
            chunksize: If greater than one, the iterables will be chopped into
                chunks of size chunksize and submitted to the process pool.
                If set to one, the items in the list will be sent one at a
                time.

        Returns:
            An iterator equivalent to: map(func, *iterables) but the calls may
            be evaluated out-of-order.

        Raises:
            TimeoutError: If the entire result iterator could not be generated
                before the given timeout.
            Exception: If fn(*args) raises for any values.
        

## ProcessPoolExecutor.shutdown#if:qmt/if:qmtw is not None {lead}
Wake up queue management thread

## ProcessPoolExecutor.shutdown#if:qmt/if:qmtw is not None/try/except:OSError/pass {lead}
Can happen in case of concurrent calls to shutdown.

## ProcessPoolExecutor.shutdown#if:qmtw/try/except:OSError/pass {lead}
Can happen in case of concurrent calls to shutdown.
