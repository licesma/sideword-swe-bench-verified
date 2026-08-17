---
style: plain
---

## <module> {doc}
Parallel building utilities.

## parallel_available {lead}
our parallel functionality only works for the forking Process

## SerialTasks {doc}
Has the same interface as ParallelTasks, but executes tasks directly.

## ParallelTasks {doc}
Executes *nproc* tasks in parallel after forking.

## ParallelTasks._result_funcs {lead}
(optional) function performed by each task on the result of main task

## ParallelTasks._args {lead}
task arguments

## ParallelTasks._procs {lead}
list of subprocesses (both started and waiting)

## ParallelTasks._precvs {lead}
list of receiving pipe connections of running subprocesses

## ParallelTasks._precvsWaiting {lead}
list of receiving pipe connections of waiting subprocesses

## ParallelTasks._pworking {lead}
number of working subprocesses

## ParallelTasks._taskid {lead}
task number of each subprocess

## ParallelTasks.join#try/finally/call:self.terminate {lead}
shutdown other child processes on failure

## make_chunks#assign:nargs {lead}
determine how many documents to read in one go

## make_chunks#if:chunksize >= maxbatch/assign:chunksize {lead}
try to improve batch size vs. number of batches

## make_chunks#return {lead}
partition documents in "chunks" that will be written by one Process
