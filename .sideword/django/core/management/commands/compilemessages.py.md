---
style: plain
---

## is_writable#try {lead}
Known side effect: updating file access/modified time to current time if
it is writable.

## Command.handle#for:dirpath, dirnames, filenames in os.walk('.', topdown=True) {lead}
Walk entire tree, looking for locale directories

## Command.handle#assign:basedirs~2 {lead}
Gather existing directories.

## Command.handle#assign:all_locales {lead}
Build locale list

## Command.handle#assign:locales~1 {lead}
Account for excluded locales

## Command.compile_messages {doc}

        Locations is a list of tuples: [(directory, file), ...]
        

## Command.compile_messages#with:concurrent.futures.ThreadPoolExecutor()/for:i, (dirpath, f) in enumerate(locations)/if:i == 0 and not is_writable(mo_path) {lead}
Check writability on first location
