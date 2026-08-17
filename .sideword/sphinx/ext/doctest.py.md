---
style: plain
---

## <module> {doc}

    sphinx.ext.doctest
    ~~~~~~~~~~~~~~~~~~

    Mimic doctest by automatically executing code snippets and checking
    their results.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## TestDirective {lead}
set up the necessary directives

## TestDirective {doc}

    Base class for doctest-related directives.
    

## TestDirective.run#assign:code {lead}
use ordinary docutils nodes for test code: they get special attributes
so that our builder recognizes them, and the other builders are happy.

## TestDirective.run#if:self.name == 'doctest'~1/if:'<BLANKLINE>' in code/assign:test {lead}
convert <BLANKLINE>s to ordinary blank lines for presentation

## TestDirective.run#if:test is not None/assign:node['test'] {lead}
only save if it differs from code

## TestDirective.run#if:self.name == 'doctest'~2/if:self.config.highlight_language in ('py', 'python')/else/assign:node['language'] {trail}
default

## TestDirective.run#if:self.name == 'doctest'~2/elif:self.name == 'testcode'/if:self.config.highlight_language in ('py', 'python')/else/assign:node['language'] {trail}
default

## TestDirective.run#if:self.name == 'doctest'~2/elif:self.name == 'testoutput'/assign:node['language'] {lead}
don't try to highlight output

## TestDirective.run#if:self.name in ('doctest', 'testoutput') and 'options' in self.options/assign:option_strings {lead}
parse doctest-like output comparison flags

## TestDirective.run#if:self.name == 'doctest' and 'pyversion' in self.options/try/if:not is_allowed_version(spec, python_version)/assign:node['options'][flag] {trail}
Skip the test

## TestGroup {lead}
helper classes

## SphinxDocTestRunner._DocTestRunner__patched_linecache_getlines#assign:m {lead}
this is overridden from DocTestRunner adding the try-except below

## SphinxDocTestRunner._DocTestRunner__patched_linecache_getlines#if:m and m.group('name') == self.test.name/try/except:IndexError {lead}
because we compile multiple doctest blocks with the same name
(viz. the group name) this might, for outer stack frames in a
traceback, get the wrong test which might not have enough examples

## DocTestBuilder {lead}
the new builder -- use sphinx-build.py -b doctest to run

## DocTestBuilder {doc}

    Runs test snippets in the documentation.
    

## DocTestBuilder.opt {lead}
default options

## DocTestBuilder.init#assign:doctest.compile {lead}
HACK HACK HACK
doctest compiles its snippets with type 'single'. That is nice
for doctest examples but unusable for multi-statement code such
as setup code -- to be able to use doctest error reporting with
that code nevertheless, we monkey-patch the "compile" it uses.

## DocTestBuilder.finish.s {lead}
write executive summary

## DocTestBuilder.write#for:docname in build_docnames/assign:doctree {lead}
no need to resolve the doctree

## DocTestBuilder.get_filename_for_node {doc}
Try to get the file which actually contains the doctest, not the
        filename of the document it's included in.

## DocTestBuilder.get_line_number {doc}
Get the real line number or admit we don't know.

## DocTestBuilder.get_line_number#if:':docstring of ' in path.basename(node.source or '') {lead}
TODO:  Work out how to store or calculate real (file-relative)
      line numbers for doctest blocks in docstrings.

## DocTestBuilder.get_line_number#if:':docstring of ' in path.basename(node.source or '')/return {lead}
The line number is given relative to the stripped docstring,
not the file.  This is correct where it is set, in
`docutils.nodes.Node.setup_child`, but Sphinx should report
relative to the file, not the docstring.

## DocTestBuilder.get_line_number#if:node.line is not None/return {lead}
TODO: find the root cause of this off by one error.

## DocTestBuilder.test_doc#assign:res_f, res_t {lead}
Separately count results from setup code

## DocTestBuilder.test_group.run_setup_cleanup#assign:sim_doctest {lead}
simulate a doctest with the code

## DocTestBuilder.test_group.run_setup_cleanup#assign:self.type {trail}
the snippet may contain multiple statements

## DocTestBuilder.test_group#if:not run_setup_cleanup(self.setup_runner, group.setup, 'setup') {lead}
run the setup code

## DocTestBuilder.test_group#if:not run_setup_cleanup(self.setup_runner, group.setup, 'setup')/return {lead}
if setup failed, don't run the group

## DocTestBuilder.test_group#for:code in group.tests {lead}
run the tests

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/try {lead}
ordinary doctests (code/output interleaved)

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/for:example in test.examples/assign:new_opt {lead}
apply directive's comparison options

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/assign:self.type {trail}
as for ordinary doctests

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/else/assign:output {lead}
testcode and output separate

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/else/assign:options[doctest.DONT_ACCEPT_BLANKLINE] {lead}
disable <BLANKLINE> processing as it is not needed

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/else/assign:m {lead}
find out if we're testing an exception

## DocTestBuilder.test_group#for:code in group.tests/if:len(code) == 1/else/assign:self.type {trail}
multiple statements again

## DocTestBuilder.test_group#for:code in group.tests/assign:test.globs {lead}
DocTest.__init__ copies the globs namespace, which we don't want

## DocTestBuilder.test_group#for:code in group.tests/call:self.test_runner.run {lead}
also don't clear the globs namespace after running the doctest

## DocTestBuilder.test_group#call:run_setup_cleanup {lead}
run the cleanup

## setup#call:app.add_config_value~1 {lead}
this config value adds to sys.path
