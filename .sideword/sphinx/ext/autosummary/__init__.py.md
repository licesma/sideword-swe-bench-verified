---
style: plain
---

## <module> {doc}

    sphinx.ext.autosummary
    ~~~~~~~~~~~~~~~~~~~~~~

    Sphinx extension that adds an autosummary:: directive, which can be
    used to generate function/method/attribute/etc. summary lists, similar
    to those output eg. by Epydoc and other API doc generation tools.

    An :autolink: role is also provided.

    autosummary directive
    ---------------------

    The autosummary directive has the form::

        .. autosummary::
           :nosignatures:
           :toctree: generated/

           module.function_1
           module.function_2
           ...

    and it generates an output table (containing signatures, optionally)

        ========================  =============================================
        module.function_1(args)   Summary line from the docstring of function_1
        module.function_2(args)   Summary line from the docstring
        ...
        ========================  =============================================

    If the :toctree: option is specified, files matching the function names
    are inserted to the toctree with the given prefix:

        generated/module.function_1
        generated/module.function_2
        ...

    Note: The file names contain the module:: or currentmodule:: prefixes.

    .. seealso:: autosummary_generate.py


    autolink role
    -------------

    The autolink role functions as ``:obj:`` when the name referred can be
    resolved to a Python object, and otherwise it becomes simple emphasis.
    This can be used as the default role to make links 'smart'.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## autosummary_toc {lead}
-- autosummary_toc node ------------------------------------------------------

## process_autosummary_toc {doc}
Insert items described in autosummary:: to the TOC tree, but do
    not generate the toctree:: list.
    

## autosummary_toc_visit_html {doc}
Hide autosummary toctree list in HTML output.

## autosummary_table {lead}
-- autosummary_table node ----------------------------------------------------

## autosummary_table_visit_html {doc}
Make the first column of the table non-breaking.

## _app {lead~1}
-- autodoc integration -------------------------------------------------------

## _app {lead~2}
current application object (used in `get_documenter()`).

## get_documenter {doc}
Get an autodoc.Documenter class suitable for documenting the given
    object.

    *obj* is the Python object to be documented, and *parent* is an
    another Python object (e.g. a module or a class) to which *obj*
    belongs to.
    

## get_documenter#if:inspect.ismodule(obj)/return {lead}
ModuleDocumenter.can_document_member always returns False

## get_documenter#if:parent is not None {lead}
Construct a fake documenter for *parent*

## get_documenter#assign:classes {lead}
Get the corrent documenter class for *obj*

## Autosummary {lead}
-- .. autosummary:: ----------------------------------------------------------

## Autosummary {doc}

    Pretty table containing short signatures and summaries of functions etc.

    autosummary can also optionally generate a hidden toctree:: node.
    

## Autosummary.import_by_name#with:mock(self.config.autosummary_mock_imports)/try/except:ImportError/try {lead}
check existence of instance attribute

## Autosummary.import_by_name#with:mock(self.config.autosummary_mock_imports)/try/except:ImportError/raise:exc {trail}
re-raise ImportError if instance attribute not found

## Autosummary.create_documenter {doc}
Get an autodoc.Documenter class suitable for documenting the given
        object.

        Wraps get_documenter and is meant as a hook for extensions.
        

## Autosummary.get_items {doc}
Try to import the given names, and return a list of
        ``[(name, signature, summary_string, real_name), ...]``.
        

## Autosummary.get_items#for:name in names/assign:self.bridge.result {trail}
initialize for each documenter

## Autosummary.get_items#for:name in names/if:not isinstance(obj, ModuleType)/assign:full_name {lead}
give explicitly separated module name, so that members
of inner classes can be documented

## Autosummary.get_items#for:name in names/assign:documenter {lead}
NB. using full_name here is important, since Documenters
    handle module prefixes slightly differently

## Autosummary.get_items#for:name in names/try~2 {lead}
try to also get a source code analyzer for attribute docs

## Autosummary.get_items#for:name in names/try~2/call:documenter.analyzer.find_attr_docs {lead}
parse right now, to get PycodeErrors on parsing (results will
be cached anyway)

## Autosummary.get_items#for:name in names/try~2/except:PycodeError/assign:documenter.analyzer {lead}
no source file -- e.g. for builtin and C modules

## Autosummary.get_items#for:name in names/try~3 {lead}
-- Grab the signature

## Autosummary.get_items#for:name in names/try~3/except:TypeError/assign:sig {lead}
the documenter does not support ``show_annotation`` option

## Autosummary.get_items#for:name in names/call:documenter.add_content {lead}
-- Grab the summary

## Autosummary.get_table {doc}
Generate a proper list of table nodes for autosummary:: directive.

        *items* is a list produced by :meth:`get_items`.
        

## strip_arg_typehint {doc}
Strip a type hint from argument definition.

## mangle_signature {doc}
Reformat a function signature to a more compact form.

## mangle_signature#assign:s~1 {lead}
Strip return type annotation

## mangle_signature#assign:s~2 {lead}
Remove parenthesis

## mangle_signature#assign:s~3 {lead}
Strip literals (which can contain things that confuse the code below)

## mangle_signature#assign:s~3/arg:r"\\\\" {trail}
escaped backslash (maybe inside string)

## mangle_signature#assign:s~4/arg:r"\\'" {trail}
escaped single quote

## mangle_signature#assign:s~5/arg:r'\\"' {trail}
escaped double quote

## mangle_signature#assign:s~6/arg:r"'[^']*'" {trail}
string literal (w/ single quote)

## mangle_signature#assign:s~7/arg:r'"[^"]*"' {trail}
string literal (w/ double quote)

## mangle_signature#while:re.search(r'\([^)]*\)', s) {lead}
Strip complex objects (maybe default value of arguments)

## mangle_signature#while:re.search(r'\([^)]*\)', s) {trail}
contents of parenthesis (ex. NamedTuple(attr=...))

## mangle_signature#while:re.search(r'<[^>]*>', s) {trail}
contents of angle brackets (ex. <object>)

## mangle_signature#while:re.search(r'{[^}]*}', s) {trail}
contents of curly brackets (ex. dict)

## mangle_signature#assign:args {lead}
Parse the signature to arguments + options

## mangle_signature#while:s/if:not m/assign:args {lead}
The rest are arguments

## mangle_signature#for:i, arg in enumerate(args) {lead}
Strip typehints

## mangle_signature#assign:sig {lead}
Produce a more compact signature

## extract_summary {doc}
Extract summary from docstring.

## extract_summary#while:doc and not doc[0].strip() {lead}
Skip a blank lines at the top

## extract_summary#for:i, piece in enumerate(doc) {lead}
If there's a blank line, then we can assume the first sentence /
paragraph has ended, so anything after shouldn't be part of the
summary

## extract_summary#assign:node {lead}
parse the docstring

## extract_summary#if:not isinstance(node[0], nodes.paragraph)/assign:summary {lead}
document starts with non-paragraph: pick up the first line

## extract_summary#if:not isinstance(node[0], nodes.paragraph)/else/assign:sentences {lead}
Try to find the "first sentence", which may span multiple lines

## extract_summary#if:not isinstance(node[0], nodes.paragraph)/else/if:len(sentences) == 1/else/for:i in range(len(sentences))/if:summary.endswith(WELL_KNOWN_ABBREVIATIONS)/elif:not node.traverse(nodes.system_message)/break {lead}
considered as that splitting by period does not break inline markups

## extract_summary#assign:summary {lead}
strip literal notation mark ``::`` from tail of summary

## limited_join {doc}
Join a number of strings to one, limiting the length to *max_chars*.

    If the string overflows this limit, replace the last fitting item by
    *overflow_marker*.

    Returns: joined_string
    

## get_import_prefixes_from_env {lead}
-- Importing items -----------------------------------------------------------

## get_import_prefixes_from_env {doc}

    Obtain current Python import prefixes (for `import_by_name`)
    from ``document.env``
    

## import_by_name {doc}
Import a Python object that has the given *name*, under one of the
    *prefixes*.  The first name that succeeds is used.
    

## _import_by_name {doc}
Import a Python object given its full name.

## _import_by_name#try/assign:modname~1 {lead}
try first interpret `name` as MODNAME.OBJ

## _import_by_name#try/assign:last_j {lead}
... then as MODNAME, MODNAME.OBJ1, MODNAME.OBJ1.OBJ2, ...

## import_ivar_by_name {doc}
Import an instance variable that has the given *name*, under one of the
    *prefixes*.  The first name that succeeds is used.
    

## autolink_role {lead}
-- :autolink: (smart default role) -------------------------------------------

## autolink_role {doc}
Smart linking role.

    Expands to ':obj:`text`' if `text` is an object that can be imported;
    otherwise expands to '*text*'.
    

## AutoLink {doc}
Smart linking role.

    Expands to ':obj:`text`' if `text` is an object that can be imported;
    otherwise expands to '*text*'.
    

## AutoLink.run#try/assign:prefixes {lead}
try to import object by name

## setup#call:app.setup_extension {lead}
I need autodoc
