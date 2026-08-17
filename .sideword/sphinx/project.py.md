---
style: plain
---

## <module> {doc}
Utility function and classes for Sphinx projects.

## Project {doc}
A project is the source code set of the Sphinx document(s).

## Project.srcdir {lead}
: Source directory.

## Project.source_suffix {lead}
: source_suffix. Same as :confval:`source_suffix`.

## Project.docnames {lead}
: The name of documents belongs to this project.

## Project.restore {doc}
Take over a result of last build.

## Project.discover {doc}
Find all document files in the source directory and put them in
        :attr:`docnames`.
        

## Project.path2doc {doc}
Return the docname for the filename if the file is a document.

        *filename* should be absolute or relative to the source directory.
        

## Project.path2doc#return {lead}
the file does not have docname

## Project.doc2path {doc}
Return the filename for the document name.

        If *basedir* is True, return as an absolute path.
        Else, return as a relative path to the source directory.
        

## Project.doc2path#for:suffix in self.source_suffix/else/assign:suffix {lead}
document does not exist
