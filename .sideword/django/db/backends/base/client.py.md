---
style: plain
---

## BaseDatabaseClient {doc}

    This class encapsulates all backend-specific methods for opening a
    client shell.
    

## BaseDatabaseClient.executable_name {lead}
This should be a string representing the name of the executable
(e.g., "psql"). Subclasses must override this.

## BaseDatabaseClient.connection {lead}
connection is an instance of BaseDatabaseWrapper.
