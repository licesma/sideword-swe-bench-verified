---
style: plain
---

## validate_file_name#if:os.path.basename(name) in {'', '.', '..'} {lead}
Remove potentially dangerous names

## validate_file_name#if:allow_relative_path/assign:path {lead}
Use PurePosixPath() because this branch is checked only in
FileField.generate_filename() where all file paths are expected to be
Unix style (with forward slashes).

## FileProxyMixin {doc}

    A mixin class used to forward file methods to an underlaying file
    object.  The internal file object has to be called "file"::

        class FileProxy(FileProxyMixin):
            def __init__(self, file):
                self.file = file
    
