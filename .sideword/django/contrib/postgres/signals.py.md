---
style: plain
---

## get_hstore_oids {doc}
Return hstore and hstore array OIDs.

## get_citext_oids {doc}
Return citext array OIDs.

## register_type_handlers#try~1/except:ProgrammingError/pass {lead}
Hstore is not available on the database.

If someone tries to create an hstore field it will error there.
This is necessary as someone may be using PSQL without extensions
installed but be using other features of contrib.postgres.

This is also needed in order to create the connection in order to
install the hstore extension.

## register_type_handlers#try~2/except:ProgrammingError/pass {lead}
citext is not available on the database.

The same comments in the except block of the above call to
register_hstore() also apply here.
