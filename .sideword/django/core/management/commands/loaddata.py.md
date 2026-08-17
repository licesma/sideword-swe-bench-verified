---
style: plain
---

## Command.handle#if:transaction.get_autocommit(self.using) {lead}
Close the DB connection -- unless we're still in a transaction. This
is required as a workaround for an edge case in MySQL: if the same
connection is used to create tables, load data, and query, the query
can return incorrect results. See Django #7572, MySQL #37735.

## Command.compression_formats {doc}
A dict mapping format names to (open function, mode arg) tuples.

## Command.compression_formats#assign:compression_formats {lead}
Forcing binary mode may be revisited after dropping Python 2 support (see #22399)

## Command.reset_sequences {doc}
Reset database sequences for the given connection and models.

## Command.fixture_count {lead}
Keep a count of the installed objects and fixtures

## Command.loaddata#for:fixture_label in fixture_labels {lead}
Django's test suite repeatedly tries to load initial_data fixtures
from apps that don't have any fixtures. Because disabling constraint
checks can be expensive on some database (especially MSSQL), bail
out early if no fixtures are found.

## Command.loaddata#assign:table_names {lead}
Since we disabled constraint checks, we must manually check for
any invalid keys that might have been added

## Command.loaddata#if:self.loaded_object_count > 0 {lead}
If we found even one object in a fixture, we need to reset the
database sequences.

## Command.save_obj {doc}
Save an object if permitted.

## Command.save_obj#if:router.allow_migrate_model(self.using, obj.object.__class__)/try/except:(DatabaseError, IntegrityError, ValueError) {lead}
psycopg2 raises ValueError if data contains NUL chars.

## Command.load_label {doc}
Load fixtures files for a given label.

## Command.load_label#for:fixture_file, fixture_dir, fixture_name in self.find_fixtures(fixture_label)/if:objects_in_fixture and show_progress/call:self.stdout.write {trail}
Add a newline after progress indicator.

## Command.load_label#for:fixture_file, fixture_dir, fixture_name in self.find_fixtures(fixture_label)/if:objects_in_fixture == 0 {lead}
Warn if the fixture we loaded contains 0 objects.

## Command.find_fixture_files_in_dir#for:candidate in glob.iglob(glob.escape(path) + '*')/if:os.path.basename(candidate) in targets/call:fixture_files_in_dir.append {lead}
Save the fixture_dir and fixture_name for future error
messages.

## Command.find_fixtures {doc}
Find fixture files for a given label.

## Command.find_fixtures#for:fixture_dir in fixture_dirs/if:len(fixture_files_in_dir) > 1 {lead}
Check kept for backwards-compatibility; it isn't clear why
duplicates are only allowed in different directories.

## Command.fixture_dirs {doc}

        Return a list of fixture directories.

        The list contains the 'fixtures' subdirectory of each installed
        application, if it exists, the directories in FIXTURE_DIRS, and the
        current directory.
        

## Command.parse_name {doc}

        Split fixture name in name, serialization format, compression format.
        
