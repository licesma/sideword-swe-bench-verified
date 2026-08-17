---
style: plain
---

## _WeakKeyDictionary {doc}
A variant of weakref.WeakKeyDictionary for unhashable objects.

    This datastructure is used to store futures for broadcasted data objects
    such as large numpy arrays or pandas dataframes that are not hashable and
    therefore cannot be used as keys of traditional python dicts.

    Futhermore using a dict with id(array) as key is not safe because the
    Python is likely to reuse id of recently collected arrays.
    

## _WeakKeyDictionary.__getitem__#if:ref() is not obj/raise:KeyError {lead}
In case of a race condition with on_destroy.

## _WeakKeyDictionary.__setitem__#try/if:ref() is not obj/raise:KeyError {lead}
In case of race condition with on_destroy.

## _WeakKeyDictionary.__setitem__.on_destroy {lead}
Insert the new entry in the mapping along with a weakref
callback to automatically delete the entry from the mapping
as soon as the object used as key is garbage collected.

## DaskDistributedBackend._scatter {lead}
Keep a reference to the scattered data to keep the ids the same

## DaskDistributedBackend.stop_call#call:self.call_data_futures.clear {lead}
The explicit call to clear is required to break a cycling reference
to the futures.

## DaskDistributedBackend._to_func_args#assign:call_data_futures {lead}
Futures that are dynamically generated during a single call to
Parallel.__call__.

## DaskDistributedBackend._to_func_args.maybe_to_futures#for:arg in args/if:f is None and call_data_futures is not None/try/except:KeyError/if:is_weakrefable(arg) and sizeof(arg) > 1e3/assign:[f] {lead}
Automatically scatter large objects to some of
the workers to avoid duplicated data transfers.
Rely on automated inter-worker data stealing if
more workers need to reuse this data
concurrently.

## DaskDistributedBackend.apply_async.callback_wrapper#if:callback is not None/call:callback/arg:result {trail}
gets called in separate thread

## DaskDistributedBackend.apply_async#assign:ref/arg:future {trail}
avoid reference cycle

## DaskDistributedBackend.apply_async#assign:future.get {trail}
monkey patch to achieve AsyncResult API

## DaskDistributedBackend.abort_everything {doc}
 Tell the client to cancel any task submitted via this instance

        joblib.Parallel will never access those results
        

## DaskDistributedBackend.retrieval_context {doc}
Override ParallelBackendBase.retrieval_context to avoid deadlocks.

        This removes thread from the worker's thread pool (using 'secede').
        Seceding avoids deadlock in nested parallelism settings.
        

## DaskDistributedBackend.retrieval_context#if:hasattr(thread_state, 'execution_state')~1 {lead}
See 'joblib.Parallel.__call__' and 'joblib.Parallel.retrieve' for how
this is used.

## DaskDistributedBackend.retrieval_context#if:hasattr(thread_state, 'execution_state')~1/call:secede {lead}
we are in a worker. Secede to avoid deadlock.
