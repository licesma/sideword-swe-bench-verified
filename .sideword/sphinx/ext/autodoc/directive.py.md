---
style: plain
---

## <module> {doc}

    sphinx.ext.autodoc.directive
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    :copyright: Copyright 2007-2017 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## AUTODOC_DEFAULT_OPTIONS {lead}
common option names for autodoc directives

## DummyOptionSpec {doc}
An option_spec allows any options.

## DummyOptionSpec.__bool__ {doc}
Behaves like some options are defined.

## DocumenterBridge {doc}
A parameters container for Documenters.

## DocumenterBridge.__init__#if:state/else/call:warnings.warn {lead}
create fake object for self.state.document.settings.tab_width

## process_documenter_options {doc}
Recognize options of Documenter from user input.

## parse_generated_content {doc}
Parse a generated content by Documenter.

## parse_generated_content#with:switch_source_input(state, content)/if:documenter.titles_allowed/assign:node.document {lead}
necessary so that the child nodes get the right source/line set

## AutodocDirective {doc}
A directive class for all autodoc directives. It works as a dispatcher of Documenters.

    It invokes a Documenter on running. After the processing, it parses and returns
    the generated content by Documenter.
    

## AutodocDirective.run#assign:objtype {lead}
look up target Documenter

## AutodocDirective.run#assign:objtype {trail}
strip prefix (auto-).

## AutodocDirective.run#try~2 {lead}
process the options with the selected documenter's option_spec

## AutodocDirective.run#try~2/except:(KeyError, ValueError, TypeError)/call:logger.error {lead}
an option is either unknown or has a wrong type

## AutodocDirective.run#assign:params {lead}
generate the output

## AutodocDirective.run#for:fn in params.filename_set {lead}
record all filenames as dependencies -- this will at least
partially make automatic invalidation possible
