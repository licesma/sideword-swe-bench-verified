---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _worker_linter {lead}
PyLinter object used by worker processes when checking files using multiprocessing
should only be used by the worker processes

## _worker_initialize {doc}
Function called to initialize a worker for a Process within a multiprocessing Pool.

    :param linter: A linter-class (PyLinter) instance pickled with dill
    :param arguments: File or module name(s) to lint and to be added to sys.path
    

## _worker_initialize#call:_worker_linter.set_reporter {lead}
On the worker process side the messages are just collected and passed back to
parent process as _worker_check_file function's return value

## _worker_initialize#call:_patch_sys_path {lead}
Patch sys.path so that each argument is importable just like in single job mode

## _worker_check_single_file#if:not _worker_linter {lead}
TODO: 3.0: Make this only str after deprecation has been removed

## _merge_mapreduce_data {doc}
Merges map/reduce data across workers, invoking relevant APIs on checkers.

## _merge_mapreduce_data#assign:collated_map_reduce_data {lead}
First collate the data and prepare it, so we can send it to the checkers for
validation. The intent here is to collect all the mapreduce data for all checker-
runs across processes - that will then be passed to a static method on the
checkers to be reduced and further processed.

## _merge_mapreduce_data#assign:original_checkers {lead}
Send the data to checkers that support/require consolidated data

## _merge_mapreduce_data#for:checker in original_checkers/if:checker.name in collated_map_reduce_data/call:checker.reduce_map_data {lead}
Assume that if the check has returned map/reduce data that it has the
reducer function

## check_parallel {doc}
Use the given linter to lint the files with given amount of workers (jobs).

    This splits the work filestream-by-filestream. If you need to do work across
    multiple files, as in the similarity-checker, then implement the map/reduce mixin functionality.
    

## check_parallel#assign:initializer {lead}
The linter is inherited by all the pool's workers, i.e. the linter
is identical to the linter object here. This is required so that
a custom PyLinter object can be used.

## check_parallel#with:multiprocessing.Pool( jobs, initializer=initializer, initargs=[dill.dumps(linter)] )/for:( worker_idx, module, file_path, base_name, messages, stats, msg_status, mapreduce_data, ) in pool.imap_unordered(_worker_check_single_file, files) {lead~1}
Maps each file to be worked on by a single _worker_check_single_file() call,
collecting any map/reduce data by checker module so that we can 'reduce' it
later.

## check_parallel#with:multiprocessing.Pool( jobs, initializer=initializer, initargs=[dill.dumps(linter)] )/for:( worker_idx, module, file_path, base_name, messages, stats, msg_status, mapreduce_data, ) in pool.imap_unordered(_worker_check_single_file, files) {lead~2}
used to merge map/reduce data across workers
