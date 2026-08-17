---
style: plain
---

## _escape_pgpass {doc}

    Escape a fragment of a PostgreSQL .pgpass file.
    

## DatabaseClient.runshell_db#try/if:passwd/assign:temp_pgpass {lead}
Create temporary .pgpass file.

## DatabaseClient.runshell_db#try/if:passwd/try/except:UnicodeEncodeError/pass {lead}
If the current locale can't encode the data, we let
the user input the password manually.

## DatabaseClient.runshell_db#try/finally/if:temp_pgpass/if:'PGPASSFILE' in os.environ {trail}
unit tests need cleanup
