---
style: plain
---

## <module> {doc}

Helpers for embarrassingly parallel code.


## <module> {lead}
Author: Gael Varoquaux < gael dot varoquaux at normalesup dot org >
Copyright: 2010, Gael Varoquaux
License: BSD 3 clause

## <module>#import:._parallel_backends~2 {lead}
Make sure that those two classes are part of the public joblib.parallel API
so that 3rd party backend implementers can import them from here.

## DEFAULT_BACKEND {lead}
name of the backend used by default by Parallel outside of any context
managed by ``parallel_backend``.

## _backend {lead}
Thread local value that can be overridden by the ``parallel_backend`` context
manager

## _register_dask {doc}
 Register Dask Backend if called with parallel_backend("dask") 

## get_active_backend {doc}
Return the active default backend

## get_active_backend#if:backend_and_jobs is not None/assign:backend, n_jobs {lead}
Try to use the backend set by the user with the context manager.

## get_active_backend#if:backend_and_jobs is not None/if:require == 'sharedmem' and not supports_sharedmem/assign:sharedmem_backend {lead}
This backend does not match the shared memory constraint:
fallback to the default thead-based backend.

## get_active_backend#assign:backend {lead}
We are outside of the scope of any parallel_backend context manager,
create the default backend instance now.

## get_active_backend#if:(require == 'sharedmem' and not supports_sharedmem) or (prefer == 'threads' and not uses_threads)/assign:backend {lead}
Make sure the selected default backend match the soft hints and
hard constraints:

## DEFAULT_MP_CONTEXT {lead}
Under Linux or OS X the default start method of multiprocessing
can cause third party libraries to crash. Under Python 3.4+ it is possible
to set an environment variable to switch the default start method from
'fork' to 'forkserver' or 'spawn' to avoid this issue albeit at the cost
of causing semantic changes and some additional pool instantiation overhead.

## BatchedCalls {doc}
Wrap a sequence of (func, args, kwargs) tuples as a single callable

## BatchedCalls.__init__#if:isinstance(backend_and_jobs, tuple)/else/assign:self._backend, self._n_jobs {lead}
this is for backward compatibility purposes. Before 0.12.6,
nested backends were returned without n_jobs indications.

## BatchedCalls.__call__#with:parallel_backend(self._backend, n_jobs=self._n_jobs) {lead}
Set the default nested backend to self._backend but do not set the
change the default number of processes to -1

## cpu_count {lead}
\##############################################################################
CPU count that works also when multiprocessing has been disabled via
the JOBLIB_MULTIPROCESSING environment variable

## cpu_count {doc}
Return the number of CPUs.

## _verbosity_filter {lead}
\##############################################################################
For verbosity

## _verbosity_filter {doc}
 Returns False for indices increasingly apart, the distance
        depending on the value of verbose.

        We use a lag increasing as the square of index
    

## delayed {lead}
\##############################################################################

## delayed {doc}
Decorator used to capture the arguments of a function.

## delayed#if:check_pickle {lead}
Try to pickle the input function, to catch the problems early when
using with multiprocessing:

## BatchCompletionCallBack {lead}
\##############################################################################

## BatchCompletionCallBack {doc}
Callback used by joblib.Parallel's multiprocessing backend.

    This callable is executed by the parent process whenever a worker process
    has returned the results of a batch of tasks.

    It is used for progress reporting, to update estimate of the batch
    processing duration and to schedule the next batch of tasks to be
    processed.

    

## register_parallel_backend {lead}
\##############################################################################

## register_parallel_backend {doc}
Register a new Parallel backend factory.

    The new backend can then be selected by passing its name as the backend
    argument to the Parallel class. Moreover, the default backend can be
    overwritten globally by setting make_default=True.

    The factory can be any callable that takes no argument and return an
    instance of ``ParallelBackendBase``.

    Warning: this function is experimental and subject to change in a future
    version of joblib.

    .. versionadded:: 0.10

    

## effective_n_jobs {doc}
Determine the number of jobs that can actually run in parallel

    n_jobs is the number of workers requested by the callers. Passing n_jobs=-1
    means requesting all available workers for instance matching the number of
    CPU cores on the worker host(s).

    This method should return a guesstimate of the number of workers that can
    actually perform work concurrently with the currently enabled default
    backend. The primary use case is to make it possible for the caller to know
    in how many chunks to slice the work.

    In general working on larger data chunks is more efficient (less scheduling
    overhead and better use of CPU cache prefetching heuristics) as long as all
    the workers have enough work to do.

    Warning: this function is experimental and subject to change in a future
    version of joblib.

    .. versionadded:: 0.10

    

## Parallel {lead}
\##############################################################################

## Parallel.__init__#if:backend is None and n_jobs is None/assign:n_jobs {lead}
If we are under a parallel_backend context manager, look up
the default number of jobs and use that instead:

## Parallel.__init__#if:n_jobs is None/assign:n_jobs {lead}
No specific context override and no specific value request:
default to 1.

## Parallel.__init__#if:backend is None/elif:isinstance(backend, ParallelBackendBase)/pass {lead}
Use provided backend as is

## Parallel.__init__#if:backend is None/elif:hasattr(backend, 'Pool') and hasattr(backend, 'Lock')/assign:self._backend_args['context'] {lead}
Make it possible to pass a custom multiprocessing context as
backend to change the start method to forkserver or spawn or
preload modules on the forkserver helper process.

## Parallel._lock {lead}
This lock is used coordinate the main thread of this process with
the async callback thread of our the pool.

## Parallel._initialize_backend {doc}
Build a process or thread pool and return the number of workers

## Parallel._initialize_backend#try/except:FallbackToBackend/assign:self._backend {lead}
Recursively initialize the backend in case of requested fallback.

## Parallel._dispatch {doc}
Queue the batch for computing, with or without multiprocessing

        WARNING: this method is not thread-safe: it should be only called
        indirectly via dispatch_one_batch.

        

## Parallel._dispatch#if:self._aborting {lead}
If job.get() catches an exception, it closes the queue:

## Parallel._dispatch#with:self._lock/call:self._jobs.insert {lead}
A job can complete so quickly than its callback is
called before we get here, causing self._jobs to
grow. To ensure correct results ordering, .insert is
used (rather than .append) in the following line

## Parallel.dispatch_next {doc}
Dispatch more data for parallel processing

        This method is meant to be called concurrently by the multiprocessing
        callback. We rely on the thread-safety of dispatch_one_batch to protect
        against concurrent consumption of the unprotected iterator.

        

## Parallel.dispatch_one_batch {doc}
Prefetch the tasks for the next batch and dispatch them.

        The effective size of the batch is computed here.
        If there are no more jobs to dispatch, return False, else return True.

        The iterator consumption and dispatching is protected by the same
        lock so calling this function should be thread safe.

        

## Parallel.dispatch_one_batch#if:self.batch_size == 'auto'/else/assign:batch_size {lead}
Fixed batch size strategy

## Parallel.dispatch_one_batch#with:self._lock/if:len(tasks) == 0/return {lead}
No more tasks available in the iterator: tell caller to stop.

## Parallel._print {doc}
Display the message on stout or stderr depending on verbosity

## Parallel._print#if:not self.verbose {lead}
XXX: Not using the logger framework: need to
learn to use logger better.

## Parallel.print_progress {doc}
Display the process of the parallel execution only a fraction
           of time, controlled by self.verbose.
        

## Parallel.print_progress#if:self._original_iterator is not None {lead}
Original job iterator becomes None once it has been fully
consumed : at this point we know the total number of jobs and we are
able to display an estimation of the remaining time based on already
completed jobs. Otherwise, we simply display the number of completed
tasks.

## Parallel.print_progress#if:self._original_iterator is not None/else/assign:total_tasks {lead}
We are finished dispatching

## Parallel.print_progress#if:self._original_iterator is not None/else/if:not index == 0 {lead}
We always display the first loop

## Parallel.print_progress#if:self._original_iterator is not None/else/if:not index == 0/assign:cursor {lead}
Display depending on the number of remaining items
A message as soon as we finish dispatching, cursor is 0

## Parallel.print_progress#if:self._original_iterator is not None/else/call:self._print {lead}
only display status if remaining time is greater or equal to 0

## Parallel.retrieve#while:self._iterating or len(self._jobs) > 0/if:len(self._jobs) == 0/call:time.sleep {lead}
Wait for an async callback to dispatch new jobs

## Parallel.retrieve#while:self._iterating or len(self._jobs) > 0/with:self._lock {lead}
We need to be careful: the job list can be filling up as
we empty it and Python list are not thread-safe by default hence
the use of the lock

## Parallel._aborting {lead~1}
Note: we catch any BaseException instead of just Exception
instances to also include KeyboardInterrupt.

## Parallel._aborting {lead~2}
Stop dispatching any new job in the async callback thread

## Parallel.retrieve#while:self._iterating or len(self._jobs) > 0/try/except:BaseException/assign:backend {lead}
If the backend allows it, cancel or kill remaining running
tasks without waiting for the results as we will raise
the exception we got back to the caller instead of returning
any result.

## Parallel.retrieve#while:self._iterating or len(self._jobs) > 0/try/except:BaseException/if:backend is not None and hasattr(backend, 'abort_everything')/assign:ensure_ready {lead}
If the backend is managed externally we need to make sure
to leave it in a working state to allow for future jobs
scheduling.

## Parallel.retrieve#while:self._iterating or len(self._jobs) > 0/try/except:BaseException/if:isinstance(exception, TransportableException)/assign:this_report {lead}
Capture exception to add information on the local
stack in addition to the distant stack

## Parallel.__call__#assign:self._aborting {lead}
A flag used to abort the dispatching of jobs in case an
exception is found

## Parallel.__call__#if:pre_dispatch == 'all' or n_jobs == 1/assign:self._original_iterator {lead}
prevent further dispatch via multiprocessing callback thread

## Parallel.__call__#if:pre_dispatch == 'all' or n_jobs == 1/else/assign:iterator {lead}
The main thread will consume the first pre_dispatch items and
the remaining items will later be lazily dispatched by async
callbacks upon task completions.

## Parallel._pickle_cache {lead}
Use a caching dict for callables that are pickled with cloudpickle to
improve performances. This cache is used only in the case of
functions that are defined in the __main__ module, functions that are
defined locally (inside another function) and lambda expressions.

## Parallel.__call__#try/assign:self._iterating {lead}
Only set self._iterating to True if at least a batch
was dispatched. In particular this covers the edge
case of Parallel used with an exhausted iterator. If
self._original_iterator is None, then this means either
that pre_dispatch == "all", n_jobs == 1 or that the first batch
was very quick and its callback already dispatched all the
remaining jobs.

## Parallel.__call__#try/if:pre_dispatch == "all" or n_jobs == 1/assign:self._iterating {lead}
The iterable was consumed all at once by the above for loop.
No need to wait for async callbacks to trigger to
consumption.

## Parallel.__call__#try/assign:elapsed_time {lead}
Make sure that we get a last message telling us we are done
