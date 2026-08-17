---
style: plain
---

## enum {lead}
No support on Python 2 if enum34 isn't installed.

## SettingsReference {doc}

    Special subclass of string which actually references a current settings
    value. It's treated as the value in memory, but serializes out to a
    settings.NAME attribute reference.
    

## OperationWriter.serialize#if:getattr(migrations, name, None) == self.operation.__class__ {lead}
See if this operation is in django.db.migrations. If it is,
We can just use the fact we already have that imported,
otherwise, we need to add an import for the operation class.

## OperationWriter.serialize#for:arg_name in operation_args[i:] {lead}
Only iterate over remaining arguments

## OperationWriter.serialize#for:arg_name in operation_args[i:]/if:arg_name in kwargs {trail}
Don't sort to maintain signature order

## MigrationWriter {doc}

    Takes a Migration instance and is able to produce the contents
    of the migration file from it.
    

## MigrationWriter.as_string {doc}

        Returns a string of the file contents.
        

## MigrationWriter.as_string#assign:operations {lead}
Deconstruct operations

## MigrationWriter.as_string#assign:dependencies {lead}
Format dependencies and write out swappable dependencies right

## MigrationWriter.as_string#for:dependency in self.migration.dependencies/if:dependency[0] == "__setting__"/else/assign:dependency {lead}
No need to output bytestrings for dependencies

## MigrationWriter.as_string#assign:migration_imports {lead}
Format imports nicely, swapping imports of functions from migration files
for comments

## MigrationWriter.as_string#if:"from django.db import models" in imports {lead}
django.db.migrations is always used, but models import may not be.
If models import exists, merge it with migrations import.

## MigrationWriter.as_string#assign:sorted_imports {lead}
Sort imports by the package / module to be imported (the part after
"from" in "from ... import ..." or after "import" in "import ...").

## MigrationWriter.as_string#if:self.migration.replaces {lead}
If there's a replaces, make a string for it

## MigrationWriter.as_string#call:items.update {lead}
Hinting that goes into comment

## MigrationWriter.basedir#try {lead}
See if we can import the migrations module directly

## MigrationWriter.basedir#assign:app_config {lead}
Alright, see if it's a direct submodule of the app

## MigrationWriter.basedir#assign:existing_dirs, missing_dirs {lead}
In case of using MIGRATION_MODULES setting and the custom package
doesn't exist, create one, starting from an existing package
