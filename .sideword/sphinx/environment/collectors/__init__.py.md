---
style: plain
---

## <module> {doc}

    sphinx.environment.collectors
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    The data collector components for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## EnvironmentCollector {doc}
An EnvironmentCollector is a specific data collector from each document.

    It gathers data and stores :py:class:`BuildEnvironment
    <sphinx.environment.BuildEnvironment>` as a database.  Examples of specific
    data would be images, download files, section titles, metadatas, index
    entries and toctrees, etc.
    

## EnvironmentCollector.clear_doc {doc}
Remove specified data of a document.

        This method is called on the removal of the document.

## EnvironmentCollector.merge_other {doc}
Merge in specified data regarding docnames from a different `BuildEnvironment`
        object which coming from a subprocess in parallel builds.

## EnvironmentCollector.process_doc {doc}
Process a document and gather specific data from it.

        This method is called after the document is read.

## EnvironmentCollector.get_updated_docs {doc}
Return a list of docnames to re-read.

        This methods is called after reading the whole of documents (experimental).
        

## EnvironmentCollector.get_outdated_docs {doc}
Return a list of docnames to re-read.

        This methods is called before reading the documents.
        
