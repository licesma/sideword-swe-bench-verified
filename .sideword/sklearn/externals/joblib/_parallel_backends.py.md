---
style: plain
---

## <module> {doc}

Backends for embarrassingly parallel code.


## ParallelBackendBase {doc}
Helper abc which defines all methods a ParallelBackend must implement

## ParallelBackendBase.effective_n_jobs {doc}
Determine the number of jobs that can actually run in parallel

        n_jobs is the number of workers requested by the callers. Passing
        n_jobs=-1 means requesting all available workers for instance matching
        the number of CPU cores on the worker host(s).

        This method should return a guesstimate of the number of workers that
        can actually perform work concurrently. The primary use case is to make
        it possible for the caller to know in how many chunks to slice the
        work.

        In general working on larger data chunks is more efficient (less
        scheduling overhead and better use of CPU cache prefetching heuristics)
        as long as all the workers have enough work to do.
        

## ParallelBackendBase.apply_async {doc}
Schedule a func to be run

## ParallelBackendBase.configure {doc}
Reconfigure the backend and return the number of workers.

        This makes it possible to reuse an existing backend instance for
        successive independent calls to Parallel with different parameters.
        

## ParallelBackendBase.terminate {doc}
Shutdown the process or thread pool

## ParallelBackendBase.compute_batch_size {doc}
Determine the optimal batch size

## ParallelBackendBase.batch_completed {doc}
Callback indicate how long it took to run a batch

## ParallelBackendBase.get_exceptions {doc}
List of exception types to be captured.

## ParallelBackendBase.abort_everything {doc}
Abort any running tasks

        This is called when an exception has been raised when executing a tasks
        and all the remaining tasks will be ignored and can therefore be
        aborted to spare computation resources.

        If ensure_ready is True, the backend should be left in an operating
        state as future tasks might be re-submitted via that same backend
        instance.

        If ensure_ready is False, the implementer of this method can decide
        to leave the backend in a closed / terminated state as no new task
        are expected to be submitted to this backend.

        Setting ensure_ready to False is an optimization that can be leveraged
        when aborting tasks via killing processes from a local process pool
        managed by the backend it-self: if we expect no new tasks, there is no
        point in re-creating a new working pool.
        

## ParallelBackendBase.abort_everything#pass {lead}
Does nothing by default: to be overridden in subclasses when canceling
tasks is possible.

## SequentialBackend {doc}
A ParallelBackend which will execute all batches sequentially.

    Does not use/create any threading objects, and hence has minimal
    overhead. Used when n_jobs == 1.
    

## SequentialBackend.effective_n_jobs {doc}
Determine the number of jobs which are going to run in parallel

## SequentialBackend.apply_async {doc}
Schedule a func to be run

## PoolManagerMixin {doc}
A helper class for managing pool of workers.

## PoolManagerMixin.effective_n_jobs {doc}
Determine the number of jobs which are going to run in parallel

## PoolManagerMixin.effective_n_jobs#if:n_jobs == 0/elif:mp is None or n_jobs is None/return {lead}
multiprocessing is not available or disabled, fallback
to sequential mode

## PoolManagerMixin.terminate {doc}
Shutdown the process or thread pool

## PoolManagerMixin.terminate#if:self._pool is not None/call:self._pool.terminate {trail}
terminate does a join()

## PoolManagerMixin.apply_async {doc}
Schedule a func to be run

## PoolManagerMixin.abort_everything {doc}
Shutdown the pool and restart a new one with the same parameters

## AutoBatchingMixin {doc}
A helper class for automagically batching jobs.

## AutoBatchingMixin.MIN_IDEAL_BATCH_DURATION {lead}
In seconds, should be big enough to hide multiprocessing dispatching
overhead.
This settings was found by running benchmarks/bench_auto_batching.py
with various parameters on various platforms.

## AutoBatchingMixin.MAX_IDEAL_BATCH_DURATION {lead}
Should not be too high to avoid stragglers: long jobs running alone
on a single worker while other workers have no work to process any more.

## AutoBatchingMixin._effective_batch_size {lead}
Batching counters

## AutoBatchingMixin.compute_batch_size {doc}
Determine the optimal batch size

## AutoBatchingMixin.compute_batch_size#if:batch_duration > 0 and batch_duration < self.MIN_IDEAL_BATCH_DURATION/assign:ideal_batch_size {lead}
The current batch size is too small: the duration of the
processing of a batch of task is not large enough to hide
the scheduling overhead.

## AutoBatchingMixin.compute_batch_size#if:batch_duration > 0 and batch_duration < self.MIN_IDEAL_BATCH_DURATION/assign:batch_size {lead}
Multiply by two to limit oscilations between min and max.

## AutoBatchingMixin.compute_batch_size#if:batch_duration > 0 and batch_duration < self.MIN_IDEAL_BATCH_DURATION/elif:batch_duration > self.MAX_IDEAL_BATCH_DURATION and old_batch_size >= 2/assign:batch_size {lead}
The current batch size is too big. If we schedule overly long
running batches some CPUs might wait with nothing left to do
while a couple of CPUs a left processing a few long running
batches. Better reduce the batch size a bit to limit the
likelihood of scheduling such stragglers.

## AutoBatchingMixin.compute_batch_size#if:batch_duration > 0 and batch_duration < self.MIN_IDEAL_BATCH_DURATION/else/assign:batch_size {lead}
No batch size adjustment

## AutoBatchingMixin.compute_batch_size#if:batch_size != old_batch_size/assign:self._smoothed_batch_duration {lead}
Reset estimation of the smoothed mean batch duration: this
estimate is updated in the multiprocessing apply_async
CallBack as long as the batch_size is constant. Therefore
we need to reset the estimate whenever we re-tune the batch
size.

## AutoBatchingMixin.batch_completed {doc}
Callback indicate how long it took to run a batch

## AutoBatchingMixin.batch_completed#if:batch_size == self._effective_batch_size/assign:old_duration {lead}
Update the smoothed streaming estimate of the duration of a batch
from dispatch to completion

## AutoBatchingMixin.batch_completed#if:batch_size == self._effective_batch_size/if:old_duration == 0/assign:new_duration {lead}
First record of duration for this batch size after the last
reset.

## AutoBatchingMixin.batch_completed#if:batch_size == self._effective_batch_size/if:old_duration == 0/else/assign:new_duration {lead}
Update the exponentially weighted average of the duration of
batch for the current effective size.

## ThreadingBackend {doc}
A ParallelBackend which will use a thread pool to execute batches in.

    This is a low-overhead backend but it suffers from the Python Global
    Interpreter Lock if the called function relies a lot on Python objects.
    Mostly useful when the execution bottleneck is a compiled extension that
    explicitly releases the GIL (for instance a Cython loop wrapped in a
    "with nogil" block or an expensive call to a library such as NumPy).
    

## ThreadingBackend.configure {doc}
Build a process or thread pool and return the number of workers

## ThreadingBackend.configure#if:n_jobs == 1/raise:FallbackToBackend {lead}
Avoid unnecessary overhead and use sequential backend instead.

## MultiprocessingBackend {doc}
A ParallelBackend which will use a multiprocessing.Pool.

    Will introduce some communication and memory overhead when exchanging
    input and output data with the with the worker Python processes.
    However, does not suffer from the Python Global Interpreter Lock.
    

## MultiprocessingBackend.JOBLIB_SPAWNED_PROCESS {lead}
Environment variables to protect against bad situations when nesting

## MultiprocessingBackend.effective_n_jobs {doc}
Determine the number of jobs which are going to run in parallel.

        This also checks if we are attempting to create a nested parallel
        loop.
        

## MultiprocessingBackend.effective_n_jobs#if:mp.current_process().daemon/if:n_jobs != 1 {lead}
Daemonic processes cannot have children

## MultiprocessingBackend.effective_n_jobs#if:not isinstance(threading.current_thread(), threading._MainThread)/call:warnings.warn {lead}
Prevent posix fork inside in non-main posix threads

## MultiprocessingBackend.configure {doc}
Build a process or thread pool and return the number of workers

## MultiprocessingBackend.configure#assign:os.environ[self.JOBLIB_SPAWNED_PROCESS] {lead}
Set an environment variable to avoid infinite loops

## MultiprocessingBackend.configure#call:gc.collect {lead}
Make sure to free as much memory as possible before forking

## MultiprocessingBackend.terminate {doc}
Shutdown the process or thread pool

## ImmediateResult.results {lead}
Don't delay the application, to avoid keeping the input
arguments in memory

## SafeFunction {doc}
Wrapper that handles the serialization of exception tracebacks.

    If an exception is triggered when calling the inner function, a copy of
    the full traceback is captured to make it possible to serialize
    it so that it can be rendered in a different Python process.
    

## SafeFunction.__call__#try/except:KeyboardInterrupt/raise:WorkerInterrupt {lead}
We capture the KeyboardInterrupt and reraise it as
something different, as multiprocessing does not
interrupt processing for a KeyboardInterrupt

## FallbackToBackend {doc}
Raised when configuration should fallback to another backend
