---
style: plain
---

## <module>#import:django.utils.connection~1 {lead}
For backwards compatibility with Django < 3.2

## DatabaseErrorWrapper {doc}

    Context manager and decorator that reraises backend-specific database
    exceptions using Django's common wrappers.
    

## DatabaseErrorWrapper.__init__ {doc}

        wrapper is a database wrapper.

        It must have a Database attribute defining PEP-249 exceptions.
        

## DatabaseErrorWrapper.__exit__#for:dj_exc_type in ( DataError, OperationalError, IntegrityError, InternalError, ProgrammingError, NotSupportedError, DatabaseError, InterfaceError, Error, )/if:issubclass(exc_type, db_exc_type)/if:dj_exc_type not in (DataError, IntegrityError) {lead}
Only set the 'errors_occurred' flag for errors that may make
the connection unusable.

## DatabaseErrorWrapper.__call__.inner {lead}
Note that we are intentionally not using @wraps here for performance
reasons. Refs #21109.

## load_backend {doc}

    Return a database backend's "base" module given a fully qualified database
    backend name, or raise an error if it doesn't exist.
    

## load_backend#if:backend_name == 'django.db.backends.postgresql_psycopg2' {lead}
This backend was renamed in Django 1.9.

## load_backend#try/except:ImportError/import:django.db.backends {lead}
The database backend wasn't found. Display a helpful error message
listing all built-in database backends.

## load_backend#try/except:ImportError/if:backend_name not in ['django.db.backends.%s' % b for b in builtin_backends]/else/raise {lead}
If there's some other error, this must be an error in Django

## ConnectionHandler.thread_critical {lead}
Connections needs to still be an actual thread local, as it's truly
thread-critical. Database backends should use @async_unsafe to protect
their code from async contexts, but this will give those contexts
separate connections in case it's needed as well. There's no cleanup
after async contexts, though, so we don't allow that if we can help it.

## ConnectionHandler.ensure_defaults {doc}

        Put the defaults into the settings dictionary for a given connection
        where no settings is provided.
        

## ConnectionHandler.prepare_test_settings {doc}

        Make sure the test settings are available in the 'TEST' sub-dictionary.
        

## ConnectionRouter.__init__ {doc}

        If routers is not specified, default to settings.DATABASE_ROUTERS.
        

## ConnectionRouter._router_func._route_db#for:router in self.routers/try/except:AttributeError/pass {lead}
If the router doesn't have a method, skip to the next one.

## ConnectionRouter.allow_relation#for:router in self.routers/try/except:AttributeError/pass {lead}
If the router doesn't have a method, skip to the next one.

## ConnectionRouter.allow_migrate#for:router in self.routers/try/except:AttributeError/continue {lead}
If the router doesn't have a method, skip to the next one.

## ConnectionRouter.get_migratable_models {doc}
Return app models allowed to be migrated on provided db.
