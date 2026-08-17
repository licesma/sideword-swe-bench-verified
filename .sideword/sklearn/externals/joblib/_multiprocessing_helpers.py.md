---
style: plain
---

## <module> {doc}
Helper module to factorize the conditional multiprocessing import logic

We use a distinct module to simplify import statements and avoid introducing
circular dependencies (for instance for the assert_spawning name).


## mp {lead}
Obtain possible configuration from the environment, assuming 1 (on)
by default, upon 0 set to None. Should instructively fail if some non
0/1 value is set.

## <module>#if:mp is not None~1 {lead}
2nd stage: validate that locking is available on the system and
           issue a warning if not

## <module>#if:mp is not None~1/try/if:sys.version_info < (3, 3) {lead}
Use the spawn context

## ctx {lead}
Using mp.Semaphore has a border effect and set the default
backend for multiprocessing. To avoid that, we use the 'spawn'
context which is available on all supported platforms.

## <module>#if:mp is not None~1/try/del:_sem {trail}
cleanup

## <module>#if:mp is not None~2 {lead}
3rd stage: backward compat for the assert_spawning helper

## <module>#if:mp is not None~2/try/import:multiprocessing.context {lead}
Python 3.4+
