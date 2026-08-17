---
style: plain
---

## DatabaseClient.settings_to_cmd_args_env#if:not dbname and not service/assign:dbname {lead}
Connect to the default 'postgres' db.

## DatabaseClient.runshell#try/call:signal.signal {lead}
Allow SIGINT to pass to psql to abort queries.

## DatabaseClient.runshell#try/finally/call:signal.signal {lead}
Restore the original SIGINT handler.
