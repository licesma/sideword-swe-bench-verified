---
style: plain
---

## Command.handle#if:transaction.get_autocommit(self.using) {lead}
Close the DB connection -- unless we're still in a transaction. This
is required as a workaround for an  edge case in MySQL: if the same
connection is used to create tables, load data, and query, the query
can return incorrect results. See Django #7572, MySQL #37735.

## Command.fixture_count {lead}
Keep a count of the installed objects and fixtures

## Command.compression_formats {lead}
Forcing binary mode may be revisited after dropping Python 2 support (see #22399)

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

## Command.load_label {doc}

        Loads fixtures files for a given label.
        

## Command.load_label#for:fixture_file, fixture_dir, fixture_name in self.find_fixtures(fixture_label)/try/if:objects and show_progress/call:self.stdout.write/arg:'' {trail}
add a newline after progress indicator

## Command.load_label#for:fixture_file, fixture_dir, fixture_name in self.find_fixtures(fixture_label)/if:objects_in_fixture == 0 {lead}
Warn if the fixture we loaded contains 0 objects.

## Command.find_fixtures {doc}

        Finds fixture files for a given label.
        

## Command.find_fixtures#for:fixture_dir in fixture_dirs/for:candidate in glob.iglob(glob_escape(path) + '*')/if:os.path.basename(candidate) in targets/call:fixture_files_in_dir.append {lead}
Save the fixture_dir and fixture_name for future error messages.

## Command.find_fixtures#for:fixture_dir in fixture_dirs/if:len(fixture_files_in_dir) > 1 {lead}
Check kept for backwards-compatibility; it isn't clear why
duplicates are only allowed in different directories.

## Command.fixture_dirs {doc}

        Return a list of fixture directories.

        The list contains the 'fixtures' subdirectory of each installed
        application, if it exists, the directories in FIXTURE_DIRS, and the
        current directory.
        

## Command.parse_name {doc}

        Splits fixture name in name, serialization format, compression format.
        
