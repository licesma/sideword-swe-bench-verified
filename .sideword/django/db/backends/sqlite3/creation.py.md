---
style: plain
---

## DatabaseCreation._create_test_db#if:not self.is_in_memory_db(test_database_name)/if:verbosity >= 1 {lead}
Erase the old test database

## DatabaseCreation._clone_test_db#if:not self.is_in_memory_db(source_database_name) {lead}
Forking automatically makes a copy of an in-memory database.

## DatabaseCreation._clone_test_db#if:not self.is_in_memory_db(source_database_name)/if:os.access(target_database_name, os.F_OK) {lead}
Erase the old test database

## DatabaseCreation._destroy_test_db#if:test_database_name and not self.is_in_memory_db(test_database_name)/call:os.remove {lead}
Remove the SQLite database file

## DatabaseCreation.test_db_signature {doc}

        Returns a tuple that uniquely identifies a test database.

        This takes into account the special cases of ":memory:" and "" for
        SQLite since the databases will be distinct despite having the same
        TEST NAME. See http://www.sqlite.org/inmemorydb.html
        
