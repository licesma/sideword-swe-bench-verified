---
style: plain
---

## DatabaseWrapper.client_class {lead}
Classes instantiated in __init__().

## DatabaseWrapper.__init__#if:Database.version_info < (2, 5, 0) {lead}
Before we get too far, make sure pysqlite 2.5+ is installed.

## DatabaseWrapper.spatialite_lib {lead}
Trying to find the location of the SpatiaLite library.
Here we are figuring out the path to the SpatiaLite library
(`libspatialite`). If it's not in the system library path (e.g., it
cannot be found by `ctypes.util.find_library`), then it may be set
manually in the settings via the `SPATIALITE_LIBRARY_PATH` setting.

## DatabaseWrapper.get_new_connection#try~1 {lead}
Enabling extension loading on the SQLite connection.

## DatabaseWrapper.get_new_connection#assign:cur {lead}
Loading the SpatiaLite library extension on the connection, and returning
the created cursor.

## DatabaseWrapper.prepare_database#with:self.cursor() {lead}
Check if spatial metadata have been initialized in the database
