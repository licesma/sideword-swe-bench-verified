---
style: sphinx
---

## <module> {doc}
A Base class for additional parsers.

## Parser {doc}

    A base class of source parsers.  The additional parsers should inherit this class instead
    of ``docutils.parsers.Parser``.  Compared with ``docutils.parsers.Parser``, this class
    improves accessibility to Sphinx APIs.

    The subclasses can access sphinx core runtime objects (app, config and env).
    

## Parser.config {lead}
: The config object

## Parser.env {lead}
: The environment object

## Parser.set_application {doc}
set_application will be called from Sphinx to set app and other instance variables

        :param sphinx.application.Sphinx app: Sphinx application object
        

## RSTParser {doc}
A reST parser for Sphinx.

## RSTParser.get_transforms {doc}

        Sphinx's reST parser replaces a transform class for smart-quotes by its own

        refs: sphinx.io.SphinxStandaloneReader
        

## RSTParser.parse {doc}
Parse text and generate a document tree.

## RSTParser.parse#if:isinstance(inputstring, str) {lead}
preprocess inputstring

## RSTParser.decorate {doc}
Preprocess reST content before parsing.
