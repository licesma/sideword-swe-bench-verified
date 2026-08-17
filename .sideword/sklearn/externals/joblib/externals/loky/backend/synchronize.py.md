---
style: plain
---

## <module> {lead}
\##############################################################################
Synchronization primitives based on our SemLock implementation

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/synchronize.py (17/02/2017)
 * Remove ctx argument for compatibility reason
 * Implementation of Condition/Event are necessary for compatibility
   with python2.7/3.3, Barrier should be reimplemented to for those
   version (but it is not used in loky).


## <module>#try {lead}
Try to import the mp.synchronize module cleanly, if it fails
raise ImportError for platforms lacking a working sem_open implementation.
See issue 3770

## <module>#assign:RECURSIVE_MUTEX, SEMAPHORE {lead}

Constants


## SemLock {lead}

Base class for semaphores and mutexes; wraps `_multiprocessing.SemLock`


## SemLock.__init__#assign:unlink_now {lead}
unlink_now is only used on win32 or when we are using fork.

## SemLock.__init__#call:semaphore_tracker.register {lead}
When the object is garbage collected or the
process shuts down we unlink the semaphore name

## SemLock._make_name#return {lead}
OSX does not support long names for semaphores

## Semaphore {lead}

Semaphore


## BoundedSemaphore {lead}

Bounded semaphore


## Lock {lead}

Non-recursive lock


## RLock {lead}

Recursive lock


## Condition {lead}

Condition variable


## Condition.wait#call:self._sleeping_count.release {lead}
indicate that this thread is going to sleep

## Condition.wait#assign:count {lead}
release lock

## Condition.wait#try/return {lead}
wait for notification or timeout

## Condition.wait#try/finally/call:self._woken_count.release {lead}
indicate that this thread has woken

## Condition.wait#try/finally/for:i in range(count) {lead}
reacquire lock

## Condition.notify#while:self._woken_count.acquire(False) {lead}
to take account of timeouts since last notify() we subtract
woken_count from sleeping_count and rezero woken_count

## Condition.notify#if:self._sleeping_count.acquire(False) {trail}
try grabbing a sleeper

## Condition.notify#if:self._sleeping_count.acquire(False)/call:self._wait_semaphore.release {trail}
wake up one sleeper

## Condition.notify#if:self._sleeping_count.acquire(False)/call:self._woken_count.acquire {trail}
wait for the sleeper to wake

## Condition.notify#if:self._sleeping_count.acquire(False)/call:self._wait_semaphore.acquire {lead}
rezero _wait_semaphore in case a timeout just happened

## Condition.notify_all#while:self._woken_count.acquire(False) {lead}
to take account of timeouts since last notify*() we subtract
woken_count from sleeping_count and rezero woken_count

## Condition.notify_all#while:self._sleeping_count.acquire(False)/call:self._wait_semaphore.release {trail}
wake up one sleeper

## Condition.notify_all#if:sleepers/for:i in range(sleepers)/call:self._woken_count.acquire {trail}
wait for a sleeper to wake

## Condition.notify_all#if:sleepers/while:self._wait_semaphore.acquire(False) {lead}
rezero wait_semaphore in case some timeouts just happened

## Event {lead}

Event

