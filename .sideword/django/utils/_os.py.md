---
style: plain
---

## safe_join {doc}

    Join one or more path components to the base path component intelligently.
    Return a normalized, absolute version of the final path.

    Raise ValueError if the final path isn't located inside of the base path
    component.
    

## safe_join#if:not normcase(final_path).startswith(normcase(base_path + sep)) and normcase(final_path) != normcase(base_path) and dirname(normcase(base_path)) != normcase(base_path) {lead}
Ensure final_path starts with base_path (using normcase to ensure we
don't false-negative on case insensitive operating systems like Windows),
further, one of the following conditions must be true:
 a) The next character is the path separator (to prevent conditions like
    safe_join("/dir", "/../d"))
 b) The final path must be the same as the base path.
 c) The base path must be the most root path (meaning either "/" or "C:\\")

## symlinks_supported {doc}

    Return whether or not creating symlinks are supported in the host platform
    and/or if they are allowed to be created (e.g. on Windows it requires admin
    permissions).
    

## to_path {doc}
Convert value to a pathlib.Path instance, if not already a Path.
