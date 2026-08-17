---
style: plain
---

## <module>#if:six.PY3 or os.name == 'nt' {lead}
Under Python 2, define our own abspath function that can handle joining
unicode paths to a current working directory that has non-ASCII characters
in it.  This isn't necessary on Windows since the Windows version of abspath
handles this correctly. It also handles drive letters differently than the
pure Python implementation, so it's best not to replace it.

## abspathu {doc}

        Version of os.path.abspath that uses the unicode representation
        of the current working directory, thus avoiding a UnicodeDecodeError
        in join when the cwd has non-ASCII characters.
        

## upath {doc}

    Always return a unicode path.
    

## npath {doc}

    Always return a native path, that is unicode on Python 3 and bytestring on
    Python 2.
    

## safe_join {doc}

    Joins one or more path components to the base path component intelligently.
    Returns a normalized, absolute version of the final path.

    The final path must be located inside of the base path component (otherwise
    a ValueError is raised).
    

## safe_join#if:not normcase(final_path).startswith(normcase(base_path + sep)) and normcase(final_path) != normcase(base_path) and dirname(normcase(base_path)) != normcase(base_path) {lead}
Ensure final_path starts with base_path (using normcase to ensure we
don't false-negative on case insensitive operating systems like Windows),
further, one of the following conditions must be true:
 a) The next character is the path separator (to prevent conditions like
    safe_join("/dir", "/../d"))
 b) The final path must be the same as the base path.
 c) The base path must be the most root path (meaning either "/" or "C:\\")

## symlinks_supported {doc}

    A function to check if creating symlinks are supported in the
    host platform and/or if they are allowed to be created (e.g.
    on Windows it requires admin permissions).
    
