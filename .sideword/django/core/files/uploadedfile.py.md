---
style: plain
---

## <module> {doc}

Classes representing uploaded files.


## UploadedFile {doc}

    A abstract uploaded file (``TemporaryUploadedFile`` and
    ``InMemoryUploadedFile`` are the built-in concrete subclasses).

    An ``UploadedFile`` object behaves somewhat like a file object and
    represents some file data that the user submitted with a form.
    

## UploadedFile._set_name#if:name is not None {lead}
Sanitize the file name so that it can't be dangerous.

## UploadedFile._set_name#if:name is not None/assign:name {lead}
Just use the basename of the file -- anything else is dangerous.

## UploadedFile._set_name#if:name is not None/if:len(name) > 255 {lead}
File names longer than 255 characters can cause problems on older OSes.

## TemporaryUploadedFile {doc}

    A file uploaded to a temporary location (i.e. stream-to-disk).
    

## TemporaryUploadedFile.temporary_file_path {doc}

        Returns the full path of this file.
        

## TemporaryUploadedFile.close#try/except:OSError/if:e.errno != errno.ENOENT/raise {lead}
Means the file was moved or deleted before the tempfile
could unlink it.  Still sets self.file.close_called and
calls self.file.file.close() before the exception

## InMemoryUploadedFile {doc}

    A file uploaded into memory (i.e. stream-to-memory).
    

## InMemoryUploadedFile.multiple_chunks#return {lead}
Since it's in memory, we'll never have multiple chunks.

## SimpleUploadedFile {doc}

    A simple representation of a file, which just has content, size, and a name.
    

## SimpleUploadedFile.from_dict {doc}

        Creates a SimpleUploadedFile object from
        a dictionary object with the following keys:
           - filename
           - content-type
           - content
        
