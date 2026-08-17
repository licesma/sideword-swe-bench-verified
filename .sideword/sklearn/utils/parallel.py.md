---
style: numpy
---

## <module> {doc}
Module that customize joblib tools for scikit-learn usage.

## _with_config {doc}
Helper function that intends to attach a config to a delayed function.

## Parallel {doc}
Tweak of :class:`joblib.Parallel` that propagates the scikit-learn configuration.

    This subclass of :class:`joblib.Parallel` ensures that the active configuration
    (thread-local) of scikit-learn is propagated to the parallel workers for the
    duration of the execution of the parallel tasks.

    The API does not change and you can refer to :class:`joblib.Parallel`
    documentation for more details.

    .. versionadded:: 1.3
    

## Parallel.__call__ {doc}
Dispatch the tasks and return the results.

        Parameters
        ----------
        iterable : iterable
            Iterable containing tuples of (delayed_function, args, kwargs) that should
            be consumed.

        Returns
        -------
        results : list
            List of results of the tasks.
        

## Parallel.__call__#assign:config {lead}
Capture the thread-local scikit-learn configuration at the time
Parallel.__call__ is issued since the tasks can be dispatched
in a different thread depending on the backend and on the value of
pre_dispatch and n_jobs.

## delayed {lead}
remove when https://github.com/joblib/joblib/issues/1071 is fixed

## delayed {doc}
Decorator used to capture the arguments of a function.

    This alternative to `joblib.delayed` is meant to be used in conjunction
    with `sklearn.utils.parallel.Parallel`. The latter captures the the scikit-
    learn configuration by calling `sklearn.get_config()` in the current
    thread, prior to dispatching the first task. The captured configuration is
    then propagated and enabled for the duration of the execution of the
    delayed function in the joblib workers.

    .. versionchanged:: 1.3
       `delayed` was moved from `sklearn.utils.fixes` to `sklearn.utils.parallel`
       in scikit-learn 1.3.

    Parameters
    ----------
    function : callable
        The function to be delayed.

    Returns
    -------
    output: tuple
        Tuple containing the delayed function, the positional arguments, and the
        keyword arguments.
    

## _FuncWrapper {doc}
Load the global configuration before calling the function.
