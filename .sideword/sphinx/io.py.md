---
style: plain
---

## <module> {doc}

    sphinx.io
    ~~~~~~~~~

    Input/Output files

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## SphinxBaseReader {doc}

    A base class of readers for Sphinx.

    This replaces reporter by Sphinx's on generating document.
    

## SphinxBaseReader.setup#assign:self._app {trail}
hold application object only for compatibility

## SphinxBaseReader.get_transforms#assign:unused {lead}
remove transforms which is not needed for Sphinx

## SphinxBaseReader.new_document {doc}
Creates a new document object which having a special reporter object good
        for logging.
        

## SphinxBaseReader.new_document#assign:document.__class__ {trail}
replace the class with patched version

## SphinxBaseReader.new_document#assign:document.transformer {lead}
substitute transformer

## SphinxBaseReader.new_document#assign:reporter {lead}
substitute reporter

## SphinxStandaloneReader {doc}

    A basic document reader for Sphinx.
    

## SphinxStandaloneReader.read_source {doc}
Read content from source and do post-process.

## SphinxStandaloneReader.read_source#assign:arg {lead}
emit "source-read" event

## SphinxI18nReader {doc}

    A document reader for i18n.

    This returns the source line number of original text as current source line number
    to let users know where the error happened.
    Because the translated texts are partial and they don't have correct line numbers.
    

## SphinxDummyWriter {doc}
Dummy writer module used for generating doctree.

## SphinxDummyWriter.supported#item:'html' {trail}
needed to keep "meta" nodes

## SphinxDummySourceClass {doc}
Bypass source object as is to cheat Publisher.

## SphinxFileInput {doc}
A basic FileInput for Sphinx.

## read_doc {doc}
Parse a document and convert to doctree.

## read_doc#assign:error_handler {lead}
set up error_handler for the target document

## read_doc#if:parser.__class__.__name__ == 'CommonMarkParser' and parser.settings_spec == ()/assign:parser.settings_spec {lead}
a workaround for recommonmark
  If recommonmark.AutoStrictify is enabled, the parser invokes reST parser
  internally.  But recommonmark-0.4.0 does not provide settings_spec for reST
  parser.  As a workaround, this copies settings_spec for RSTParser to the
  CommonMarkParser.

## read_doc#if:input_class/assign:source {lead}
Sphinx-1.8 style

## read_doc#if:input_class/else/assign:pub {lead}
Sphinx-2.0 style
