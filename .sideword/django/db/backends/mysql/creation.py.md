---
style: plain
---

## DatabaseCreation._execute_create_test_db#try/except:Exception/if:len(e.args) < 1 or e.args[0] != 1007/call:self.log {lead}
All errors except "database exists" (1007) cancel tests.

## DatabaseCreation._clone_test_db#with:self._nodb_cursor()/try/except:Exception/if:keepdb/return {lead}
If the database should be kept, skip everything else.

## DatabaseCreation._clone_db#with:subprocess.Popen(dump_cmd, stdout=subprocess.PIPE, env=dump_env)/with:subprocess.Popen(load_cmd, stdin=dump_proc.stdout, stdout=subprocess.DEVNULL, env=load_env)/call:dump_proc.stdout.close {lead}
Allow dump_proc to receive a SIGPIPE if the load process exits.
