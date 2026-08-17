---
style: plain
---

## Command.handle#assign:db_name {lead}
Create a test database.

## Command.handle#call:call_command~1 {lead}
Import the fixture data into the test database.

## Command.handle#assign:shutdown_message {lead}
Run the development server. Turn off auto-reloading because it causes
a strange error -- it causes this handle() method to be called
multiple times.
