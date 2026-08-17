---
style: plain
---

## <module>#import:time {lead}
\##############################################################################
Reusable ProcessPoolExecutor

author: Thomas Moreau and Olivier Grisel


## STRING_TYPE {lead}
Python 2 compat helper

## _executor_lock {lead}
Singleton executor and id management

## _get_next_executor_id {doc}
Ensure that each successive executor instance has a unique, monotonic id.

    The purpose of this monotonic id is to help debug and test automated
    instance creation.
    

## get_reusable_executor {doc}
Return the current ReusableExectutor instance.

    Start a new instance if it has not been started already or if the previous
    instance was left in a broken state.

    If the previous instance does not have the requested number of workers, the
    executor is dynamically resized to adjust the number of workers prior to
    returning.

    Reusing a singleton instance spares the overhead of starting new worker
    processes and importing common python packages each time.

    ``max_workers`` controls the maximum number of tasks that can be running in
    parallel in worker processes. By default this is set to the number of
    CPUs on the host.

    Setting ``timeout`` (in seconds) makes idle workers automatically shutdown
    so as to release system resources. New workers are respawn upon submission
    of new tasks so that ``max_workers`` are available to accept the newly
    submitted tasks. Setting ``timeout`` to around 100 times the time required
    to spawn new processes and import packages in them (on the order of 100ms)
    ensures that the overhead of spawning workers is negligible.

    Setting ``kill_workers=True`` makes it possible to forcibly interrupt
    previously spawned jobs to get a new instance of the reusable executor
    with new constructor argument values.

    The ``job_reducers`` and ``result_reducers`` are used to customize the
    pickling of tasks and results send to the executor.

    When provided, the ``initializer`` is run first in newly spawned
    processes with argument ``initargs``.
    

## get_reusable_executor#with:_executor_lock/if:executor is None/else/if:executor._flags.broken or executor._flags.shutdown or not reuse/return {lead}
Recursive call to build a new instance

## _ReusablePoolExecutor._max_workers {lead}
If the queue_management_thread has not been started
then no processes have been spawned and we can just
update _max_workers and return

## _ReusablePoolExecutor._resize#with:self._submit_resize_lock/with:self._processes_management_lock {lead}
Some process might have returned due to timeout so check how many
children are still alive. Use the _process_management_lock to
ensure that no process are spawned or timeout during the resize.

## _ReusablePoolExecutor._wait_job_completion {doc}
Wait for the cache to be empty before resizing the pool.

## _ReusablePoolExecutor._wait_job_completion#if:len(self._pending_work_items) > 0 {lead}
Issue a warning to the user about the bad effect of this usage.

## _ReusablePoolExecutor._wait_job_completion#while:len(self._pending_work_items) > 0 {lead}
Wait for the completion of the jobs

## _ReusablePoolExecutor._setup_queues#assign:queue_size {lead}
As this executor can be resized, use a large queue size to avoid
underestimating capacity and introducing overhead
