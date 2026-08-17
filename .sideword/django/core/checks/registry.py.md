---
style: plain
---

## Tags {doc}

    Built-in tags for internal checks.
    

## CheckRegistry.register {doc}

        Can be used as a function or a decorator. Register given function
        `f` labeled with given `tags`. The function should receive **kwargs
        and return list of Errors and Warnings.

        Example::

            registry = CheckRegistry()
            @registry.register('mytag', 'anothertag')
            def my_check(apps, **kwargs):
                # ... perform checks and collect `errors` ...
                return errors
            # or
            registry.register(my_check, 'mytag', 'anothertag')
        

## CheckRegistry.run_checks {doc}

        Run all registered checks and return list of Errors and Warnings.
        

## CheckRegistry.run_checks#if:tags is not None/else/assign:checks {lead}
By default, 'database'-tagged checks are not run as they do more
than mere static code analysis.
