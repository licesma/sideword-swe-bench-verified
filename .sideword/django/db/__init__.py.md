---
style: plain
---

## DefaultConnectionProxy {lead}
DatabaseWrapper.__init__() takes a dictionary, not a settings module, so we
manually create the dictionary from the settings, passing only the settings
that the database backends care about.
We load all these up for backwards compatibility, you should use
connections['default'] instead.

## DefaultConnectionProxy {doc}

    Proxy for accessing the default DatabaseWrapper object's attributes. If you
    need to access the DatabaseWrapper object itself, use
    connections[DEFAULT_DB_ALIAS] instead.
    

## reset_queries {lead}
Register an event to reset saved queries when a Django request is started.

## close_old_connections {lead}
Register an event to reset transaction state and close connections past
their lifetime.
