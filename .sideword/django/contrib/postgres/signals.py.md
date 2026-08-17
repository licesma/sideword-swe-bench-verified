---
style: plain
---

## register_hstore_handler#try/except:ProgrammingError/pass {lead}
Hstore is not available on the database.

If someone tries to create an hstore field it will error there.
This is necessary as someone may be using PSQL without extensions
installed but be using other features of contrib.postgres.

This is also needed in order to create the connection in order to
install the hstore extension.
