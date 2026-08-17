---
style: google
---

## <module> {lead}
\##############################################################################
Backport concurrent.futures for python2.7/3.3

author: Thomas Moreau and Olivier Grisel

adapted from concurrent/futures/_base.py (17/02/2017)
 * Do not use yield from
 * Use old super syntax

Copyright 2009 Brian Quinlan. All Rights Reserved.
Licensed to PSF under a Contributor Agreement.

## PENDING {lead}
Possible future states (for internal use by the futures package).

## CANCELLED {lead}
The future was cancelled by the user...

## CANCELLED_AND_NOTIFIED {lead}
...and _Waiter.add_cancelled() was called by a worker.

## LOGGER {lead}
Logger for internal use by the futures package.

## Error {doc}
Base class for all future-related exceptions.

## CancelledError {doc}
The Future was cancelled.

## TimeoutError {doc}
The operation exceeded the given deadline.

## _Waiter {doc}
Provides the event that wait() and as_completed() block on.

## _AsCompletedWaiter {doc}
Used by as_completed().

## _FirstCompletedWaiter {doc}
Used by wait(return_when=FIRST_COMPLETED).

## _AllCompletedWaiter {doc}
Used by wait(return_when=FIRST_EXCEPTION and ALL_COMPLETED).

## _AcquireFutures {doc}
A context manager that does an ordered acquire of Future conditions.
        

## as_completed {doc}
An iterator over the given futures that yields each as it completes.

        Args:
            fs: The sequence of Futures (possibly created by different
                Executors) to iterate over.
            timeout: The maximum number of seconds to wait. If None, then there
                is no limit on the wait time.

        Returns:
            An iterator that yields the given Futures as they complete
            (finished or cancelled). If any given Futures are duplicated, they
            will be returned once.

        Raises:
            TimeoutError: If the entire result iterator could not be generated
                before the given timeout.
        

## wait {doc}
Wait for the futures in the given sequence to complete.

        Args:
            fs: The sequence of Futures (possibly created by different
                Executors) to wait upon.
            timeout: The maximum number of seconds to wait. If None, then there
                is no limit on the wait time.
            return_when: Indicates when this function should return. The
                options are:

                FIRST_COMPLETED - Return when any future finishes or is
                                cancelled.
                FIRST_EXCEPTION - Return when any future finishes by raising an
                                exception. If no future raises an exception
                                then it is equivalent to ALL_COMPLETED.
                ALL_COMPLETED -   Return when all futures finish or are
                                cancelled.

        Returns:
            A named 2-tuple of sets. The first set, named 'done', contains the
            futures that completed (is finished or cancelled) before the wait
            completed. The second set, named 'not_done', contains uncompleted
            futures.
        

## _BaseFuture {doc}
Represents the result of an asynchronous computation.

## _BaseFuture.__init__ {doc}
Initializes the future. Should not be called by clients.

## _BaseFuture.cancel {doc}
Cancel the future if possible.

            Returns True if the future was cancelled, False otherwise. A future
            cannot be cancelled if it is running or has already completed.
            

## _BaseFuture.cancelled {doc}
Return True if the future was cancelled.

## _BaseFuture.running {doc}
Return True if the future is currently executing.

## _BaseFuture.done {doc}
Return True of the future was cancelled or finished executing.
            

## _BaseFuture.add_done_callback {doc}
Attaches a callable that will be called when the future finishes.

            Args:
                fn: A callable that will be called with this future as its only
                    argument when the future completes or is cancelled. The
                    callable will always be called by a thread in the same
                    process in which it was added. If the future has already
                    completed or been cancelled then the callable will be
                    called immediately. These callables are called in the order
                    that they were added.
            

## _BaseFuture.result {doc}
Return the result of the call that the future represents.

            Args:
                timeout: The number of seconds to wait for the result if the
                    future isn't done. If None, then there is no limit on the
                    wait time.

            Returns:
                The result of the call that the future represents.

            Raises:
                CancelledError: If the future was cancelled.
                TimeoutError: If the future didn't finish executing before the
                    given timeout.
                Exception: If the call raised then that exception will be
                raised.
            

## _BaseFuture.exception {doc}
Return the exception raised by the call that the future
            represents.

            Args:
                timeout: The number of seconds to wait for the exception if the
                    future isn't done. If None, then there is no limit on the
                    wait time.

            Returns:
                The exception raised by the call that the future represents or
                None if the call completed without raising.

            Raises:
                CancelledError: If the future was cancelled.
                TimeoutError: If the future didn't finish executing before the
                    given timeout.
            

## _BaseFuture.set_running_or_notify_cancel {lead}
The following methods should only be used by Executors and in tests.

## _BaseFuture.set_running_or_notify_cancel {doc}
Mark the future as running or process any cancel notifications.

            Should only be used by Executor implementations and unit tests.

            If the future has been cancelled (cancel() was called and returned
            True) then any threads waiting on the future completing (though
            calls to as_completed() or wait()) are notified and False is
            returned.

            If the future was not cancelled then it is put in the running state
            (future calls to running() will return True) and True is returned.

            This method should be called by Executor implementations before
            executing the work associated with this future. If this method
            returns False then the work should not be executed.

            Returns:
                False if the Future was cancelled, True otherwise.

            Raises:
                RuntimeError: if this method was already called or if
                    set_result() or set_exception() was called.
            

## _BaseFuture.set_running_or_notify_cancel#with:self._condition/if:self._state == CANCELLED/return {lead}
self._condition.notify_all() is not necessary because
self.cancel() triggers a notification.

## _BaseFuture.set_result {doc}
Sets the return value of work associated with the future.

            Should only be used by Executor implementations and unit tests.
            

## _BaseFuture.set_exception {doc}
Sets the result of the future as being the given exception.

            Should only be used by Executor implementations and unit tests.
            

## Executor {doc}
This is an abstract base class for concrete asynchronous executors.
        

## Executor.submit {doc}
Submits a callable to be executed with the given arguments.

            Schedules the callable to be executed as fn(*args, **kwargs) and
            returns a Future instance representing the execution of the
            callable.

            Returns:
                A Future representing the given call.
            

## Executor.map {doc}
Returns an iterator equivalent to map(fn, iter).

            Args:
                fn: A callable that will take as many arguments as there are
                    passed iterables.
                timeout: The maximum number of seconds to wait. If None, then
                    there is no limit on the wait time.
                chunksize: The size of the chunks the iterable will be broken
                    into before being passed to a child process. This argument
                    is only used by ProcessPoolExecutor; it is ignored by
                    ThreadPoolExecutor.

            Returns:
                An iterator equivalent to: map(func, *iterables) but the calls
                may be evaluated out-of-order.

            Raises:
                TimeoutError: If the entire result iterator could not be
                    generated before the given timeout.
                Exception: If fn(*args) raises for any values.
            

## Executor.map.result_iterator {lead}
Yield must be hidden in closure so that the futures are submitted
before the first iterator value is required.

## Executor.shutdown {doc}
Clean-up the resources associated with the Executor.

            It is safe to call this method several times. Otherwise, no other
            methods can be called after this one.

            Args:
                wait: If True then shutdown will not return until all running
                    futures have finished executing and the resources used by
                    the executor have been reclaimed.
            

## Future {lead}
To make loky._base.Future instances awaitable  by concurrent.futures.wait,
derive our custom Future class from _BaseFuture. _invoke_callback is the only
modification made to this class in loky.
