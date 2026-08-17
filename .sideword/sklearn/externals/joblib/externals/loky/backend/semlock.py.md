---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Ctypes implementation for posix semaphore.

author: Thomas Moreau and Olivier Grisel

adapted from cpython/Modules/_multiprocessing/semaphore.c (17/02/2017)
 * use ctypes to access pthread semaphores and provide a full python
   semaphore management.
 * For OSX, as no sem_getvalue is not implemented, Semaphore with value > 1
   are not guaranteed to work.
 * Only work with LokyProcess on posix


## SEM_FAILURE {lead}
As we need to use ctypes return types for semlock object, failure value
needs to be cast to proper python value. Unix failure convention is to
return 0, whereas OSX returns -1

## RECURSIVE_MUTEX {lead}
Semaphore types

## SEM_OFLAG {lead}
Semaphore constants

## _sem_open {doc}
 Construct or retrieve a semaphore with the given name

    If value is None, try to retrieve an existing named semaphore.
    Else create a new semaphore with the given value
    

## _sem_timedwait#assign:deadline {lead}
PERFORMANCE WARNING
No sem_timedwait on OSX so we implement our own method. This method can
degrade performances has the wait can have a latency up to 20 msecs

## _sem_timedwait#while:True/assign:res {lead}
Poll the sem file

## _sem_timedwait#while:True/assign:now {lead}
check for timeout

## _sem_timedwait#while:True/assign:difference {lead}
calculate how much time left and check the delay is not too long
-- maximum is 20 msecs

## _sem_timedwait#while:True/call:time.sleep {lead}
Sleep and increase delay

## SemLock {doc}
ctypes wrapper to the unix semaphore

## SemLock.release#if:self.kind == RECURSIVE_MUTEX/else/if:sys.platform == 'darwin'/if:self.maxvalue == 1 {lead}
Handle broken get_value for mac ==> only Lock will work
as sem_get_value do not work properly

## SemLock._is_zero#if:sys.platform == 'darwin'/if:pthread.sem_trywait(self.handle) < 0 {lead}
Handle broken get_value for mac ==> only Lock will work
as sem_get_value do not work properly
