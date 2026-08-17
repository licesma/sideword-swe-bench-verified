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
            def my_check(app_configs, **kwargs):
                # ... perform checks and collect `errors` ...
                return errors
            # or
            registry.register(my_check, 'mytag', 'anothertag')
        

## CheckRegistry.run_checks {doc}

        Run all registered checks and return list of Errors and Warnings.
        
