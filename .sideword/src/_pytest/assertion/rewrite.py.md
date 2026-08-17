---
style: plain
---

## <module> {doc}
Rewrite assertion AST to produce nice error messages.

## PYTEST_TAG {lead}
pytest caches rewritten pycs in pycache dirs

## AssertionRewritingHook {doc}
PEP302/PEP451 import hook which rewrites asserts.

## AssertionRewritingHook._writing_pyc {lead}
flag to guard against trying to rewrite a pyc file while we are already writing another pyc file,
which might result in infinite recursion (#3506)

## AssertionRewritingHook._find_spec {lead}
Indirection so we can mock calls to find_spec originated from the hook during testing

## AssertionRewritingHook.find_spec#assign:spec {lead}
Type ignored because mypy is confused about the `self` binding here.

## AssertionRewritingHook.find_spec#if:spec is None or spec.origin is None or not isinstance(spec.loader, importlib.machinery.SourceFileLoader) or not os.path.exists(spec.origin)/return {lead~1}
the import machinery could not find a file to import

## AssertionRewritingHook.find_spec#if:spec is None or spec.origin is None or not isinstance(spec.loader, importlib.machinery.SourceFileLoader) or not os.path.exists(spec.origin)/return {lead~2}
this is a namespace package (without `__init__.py`)
there's nothing to rewrite there

## AssertionRewritingHook.find_spec#if:spec is None or spec.origin is None or not isinstance(spec.loader, importlib.machinery.SourceFileLoader) or not os.path.exists(spec.origin)/return {lead~3}
we can only rewrite source files

## AssertionRewritingHook.find_spec#if:spec is None or spec.origin is None or not isinstance(spec.loader, importlib.machinery.SourceFileLoader) or not os.path.exists(spec.origin)/return {lead~4}
if the file doesn't exist, we can't rewrite it

## AssertionRewritingHook.create_module#return {trail}
default behaviour is fine

## AssertionRewritingHook.exec_module#assign:write {lead}
The requested module looks like a test file, so rewrite it. This is
the most magical part of the process: load the source, rewrite the
asserts, and load the rewritten source. We also cache the rewritten
module code in a special pyc. We must be aware of the possibility of
concurrent pytest processes rewriting and loading pycs. To avoid
tricky race conditions, we maintain the following invariant: The
cached pyc is always a complete, valid pyc. Operations on it must be
atomic. POSIX's atomic rename comes in handy.

## AssertionRewritingHook.exec_module#assign:co {lead}
Notice that even if we're in a read-only directory, I'm going
to check for a cached pyc. This may not be optimal...

## AssertionRewritingHook._early_rewrite_bailout {doc}
A fast way to get out of rewriting modules.

        Profiling has shown that the call to PathFinder.find_spec (inside of
        the find_spec from this class) is a major slowdown, so, this method
        tries to filter what we're sure won't be rewritten before getting to
        it.
        

## AssertionRewritingHook._early_rewrite_bailout#if:self.session is not None and not self._session_paths_checked/for:initial_path in self.session._initialpaths/assign:parts {lead}
Make something as c:/projects/my_project/path.py ->
    ['c:', 'projects', 'my_project', 'path.py']

## AssertionRewritingHook._early_rewrite_bailout#if:self.session is not None and not self._session_paths_checked/for:initial_path in self.session._initialpaths/call:self._basenames_to_check_rewrite.add {lead}
add 'path' to basenames to be checked.

## AssertionRewritingHook._early_rewrite_bailout#assign:parts {lead}
Note: conftest already by default in _basenames_to_check_rewrite.

## AssertionRewritingHook._early_rewrite_bailout#assign:path {lead}
For matching the name it must be as if it was a filename.

## AssertionRewritingHook._early_rewrite_bailout#for:pat in self.fnpats/if:os.path.dirname(pat) {lead}
if the pattern contains subdirectories ("tests/**.py" for example) we can't bail out based
on the name alone because we need to match against the full path

## AssertionRewritingHook._should_rewrite#if:os.path.basename(fn) == "conftest.py" {lead}
always rewrite conftest files

## AssertionRewritingHook._should_rewrite#assign:fn_path {lead}
modules not passed explicitly on the command line are only
rewritten if they match the naming convention for test files

## AssertionRewritingHook.mark_rewrite {doc}
Mark import names as needing to be rewritten.

        The named module or package as well as any nested modules will
        be rewritten on import.
        

## AssertionRewritingHook.get_data {doc}
Optional PEP302 get_data API.

## _write_pyc_fp#call:fp.write~1 {lead}
Technically, we don't have to have the same pyc format as
(C)Python, since these "pycs" should never be seen by builtin
import. However, there's little reason to deviate.

## _write_pyc_fp#assign:flags {lead}
https://www.python.org/dev/peps/pep-0552/

## _write_pyc_fp#assign:mtime {lead}
as of now, bytecode header expects 32-bit numbers for size and mtime (#4903)

## _write_pyc_fp#call:fp.write~3 {lead}
"<LL" stands for 2 unsigned longs, little-endian.

## _write_pyc~1#try/except:OSError/return {lead}
we ignore any failure to write the cache file
there are many reasons, permission-denied, pycache dir being a
file etc.

## _write_pyc~2#try~2/except:OSError/return {lead}
we ignore any failure to write the cache file
there are many reasons, permission-denied, pycache dir being a
file etc.

## _rewrite_test {doc}
Read and rewrite *fn* and return the code object.

## _read_pyc {doc}
Possibly read a pytest pyc containing rewritten code.

    Return rewritten code if successful or None if not.
    

## _read_pyc#with:fp/if:len(data) != (16) {lead}
Check for invalid or out of date pyc file.

## rewrite_asserts {doc}
Rewrite the assert statements in mod.

## _saferepr {doc}
Get a safe repr of an object for assertion error messages.

    The assertion formatting (util.format_explanation()) requires
    newlines to be escaped since they are a special character for it.
    Normally assertion.util.format_explanation() does this but for a
    custom repr it is possible to contain one of the special escape
    sequences, especially '\n{' and '\n}' are likely to be present in
    JSON reprs.
    

## _get_maxsize_for_saferepr {doc}
Get `maxsize` configuration for saferepr based on the given config object.

## _format_assertmsg {doc}
Format the custom assertion message given.

    For strings this simply replaces newlines with '\n~' so that
    util.format_explanation() will preserve them instead of escaping
    newlines.  For other objects saferepr() is used first.
    

## _format_assertmsg#assign:replaces {lead}
reprlib appears to have a bug which means that if a string
contains a newline it gets escaped, however if an object has a
.__repr__() which contains newlines it does not get escaped.
However in either case we want to preserve the newline.

## _check_if_assertion_pass_impl {doc}
Check if any plugins implement the pytest_assertion_pass hook
    in order not to generate explanation unnecessarily (might be expensive).

## BINOP_MAP#key:ast.Mod {trail}
escaped for string formatting

## traverse_node {doc}
Recursively yield node and all its children in depth-first order.

## _get_assertion_exprs {doc}
Return a mapping from {lineno: "assertion test expression"}.

## _get_assertion_exprs#for:tp, source, (lineno, offset), _, line in tokens/if:tp == tokenize.NAME and source == "assert"/elif:assert_lineno is not None/if:tp == tokenize.OP and source in "([{" {lead}
keep track of depth for the assert-message `,` lookup

## _get_assertion_exprs#for:tp, source, (lineno, offset), _, line in tokens/if:tp == tokenize.NAME and source == "assert"/elif:assert_lineno is not None/if:not lines/elif:depth == 0 and tp == tokenize.OP and source == "," {lead}
a non-nested comma separates the expression from the message

## _get_assertion_exprs#for:tp, source, (lineno, offset), _, line in tokens/if:tp == tokenize.NAME and source == "assert"/elif:assert_lineno is not None/if:not lines/elif:depth == 0 and tp == tokenize.OP and source == ","/if:lineno in seen_lines and len(lines) == 1 {lead}
one line assert with message

## _get_assertion_exprs#for:tp, source, (lineno, offset), _, line in tokens/if:tp == tokenize.NAME and source == "assert"/elif:assert_lineno is not None/if:not lines/elif:depth == 0 and tp == tokenize.OP and source == ","/if:lineno in seen_lines and len(lines) == 1/elif:lineno in seen_lines {lead}
multi-line assert with message

## _get_assertion_exprs#for:tp, source, (lineno, offset), _, line in tokens/if:tp == tokenize.NAME and source == "assert"/elif:assert_lineno is not None/if:not lines/elif:depth == 0 and tp == tokenize.OP and source == ","/if:lineno in seen_lines and len(lines) == 1/else {lead}
multi line assert with escapd newline before message

## AssertionRewriter {doc}
Assertion rewriting implementation.

    The main entrypoint is to call .run() with an ast.Module instance,
    this will then find all the assert statements and rewrite them to
    provide intermediate values and a detailed assertion error.  See
    http://pybites.blogspot.be/2011/07/behind-scenes-of-pytests-new-assertion.html
    for an overview of how this works.

    The entry point here is .run() which will iterate over all the
    statements in an ast.Module and for each ast.Assert statement it
    finds call .visit() with it.  Then .visit_Assert() takes over and
    is responsible for creating new ast statements to replace the
    original assert statement: it rewrites the test of an assertion
    to provide intermediate values and replace it with an if statement
    which raises an assertion error with a detailed explanation in
    case the expression is false and calls pytest_assertion_pass hook
    if expression is true.

    For this .visit_Assert() uses the visitor pattern to visit all the
    AST nodes of the ast.Assert.test field, each visit call returning
    an AST node and the corresponding explanation string.  During this
    state is kept in several instance attributes:

    :statements: All the AST statements which will replace the assert
       statement.

    :variables: This is populated by .variable() with each variable
       used by the statements so that they can all be set to None at
       the end of the statements.

    :variable_counter: Counter to create new unique variables needed
       by statements.  Variables are created using .variable() and
       have the form of "@py_assert0".

    :expl_stmts: The AST statements which will be executed to get
       data from the assertion.  This is the code which will construct
       the detailed assertion message that is used in the AssertionError
       or for the pytest_assertion_pass hook.

    :explanation_specifiers: A dict filled by .explanation_param()
       with %-formatting placeholders and their corresponding
       expressions to use in the building of an assertion message.
       This is used by .pop_format_context() to build a message.

    :stack: A stack of the explanation_specifiers dicts maintained by
       .push_format_context() and .pop_format_context() which allows
       to build another %-formatted string while already building one.

    This state is reset on every new assert statement visited and used
    by the other visitors.
    

## AssertionRewriter.run {doc}
Find all assert statements in *mod* and rewrite them.

## AssertionRewriter.run#if:not mod.body/return {lead}
Nothing to do.

## AssertionRewriter.run#assign:doc {lead}
We'll insert some special imports at the top of the module, but after any
docstrings and __future__ imports, so first figure out where that is.

## AssertionRewriter.run#if:isinstance(item, ast.FunctionDef) and item.decorator_list {lead}
Special case: for a decorated function, set the lineno to that of the
first decorator, not the `def`. Issue #4984.

## AssertionRewriter.run#if:sys.version_info >= (3, 10) {lead}
Now actually insert the special imports.

## AssertionRewriter.run#assign:nodes {lead}
Collect asserts.

## AssertionRewriter.run#while:nodes/for:name, field in ast.iter_fields(node)/if:isinstance(field, list)/for:i, child in enumerate(field)/if:isinstance(child, ast.Assert)/call:new.extend {lead}
Transform assert.

## AssertionRewriter.run#while:nodes/for:name, field in ast.iter_fields(node)/if:isinstance(field, list)/elif:isinstance(field, ast.AST) and not isinstance(field, ast.expr)/call:nodes.append {lead}
Don't recurse into expressions as they can't contain
asserts.

## AssertionRewriter.variable {doc}
Get a new variable.

## AssertionRewriter.variable#assign:name {lead}
Use a character invalid in python identifiers to avoid clashing.

## AssertionRewriter.assign {doc}
Give *expr* a name.

## AssertionRewriter.display {doc}
Call saferepr on the expression.

## AssertionRewriter.helper {doc}
Call a helper in this module.

## AssertionRewriter.builtin {doc}
Return the builtin called *name*.

## AssertionRewriter.explanation_param {doc}
Return a new named %-formatting placeholder for expr.

        This creates a %-formatting placeholder for expr in the
        current formatting context, e.g. ``%(py0)s``.  The placeholder
        and expr are placed in the current format context so that it
        can be used on the next call to .pop_format_context().
        

## AssertionRewriter.push_format_context {doc}
Create a new formatting context.

        The format context is used for when an explanation wants to
        have a variable value formatted in the assertion message.  In
        this case the value required can be added using
        .explanation_param().  Finally .pop_format_context() is used
        to format a string of %-formatted values as added by
        .explanation_param().
        

## AssertionRewriter.pop_format_context {doc}
Format the %-formatted string with current format context.

        The expl_expr should be an str ast.expr instance constructed from
        the %-placeholders created by .explanation_param().  This will
        add the required code to format said string to .expl_stmts and
        return the ast.Name instance of the formatted string.
        

## AssertionRewriter.generic_visit {doc}
Handle expressions we don't have custom code for.

## AssertionRewriter.visit_Assert {doc}
Return the AST statements to replace the ast.Assert instance.

        This rewrites the test of an assertion to provide
        intermediate values and replace it with an if statement which
        raises an assertion error with a detailed explanation in case
        the expression is false.
        

## AssertionRewriter.visit_Assert#if:isinstance(assert_.test, ast.Tuple) and len(assert_.test.elts) >= 1/assert:self.module_path is not None {lead}
TODO: This assert should not be needed.

## AssertionRewriter.visit_Assert#assign:top_condition, explanation {lead}
Rewrite assert into a bunch of statements.

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2 {trail}
Experimental pytest_assertion_pass hook

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/if:assert_.msg {lead}
Failed

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/assign:fmt_pass {lead}
Passed

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/assign:hook_impl_test {lead}
If any hooks implement assert_pass hook

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/assign:main_test {lead}
Test for assertion condition

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/else {trail}
Original assertion rewriting

## AssertionRewriter.visit_Assert#if:self.enable_assertion_pass_hook~2/else/assign:body {lead}
Create failure message.

## AssertionRewriter.visit_Assert#if:self.variables {lead}
Clear temporary variables by setting them to None.

## AssertionRewriter.visit_Assert#for:stmt in self.statements {lead}
Fix locations (line numbers/column offsets).

## AssertionRewriter.visit_Name#assign:locs {lead}
Display the repr of the name if it's a local variable or
_should_repr_global_name() thinks it's acceptable.

## AssertionRewriter.visit_BoolOp#for:i, v in enumerate(boolop.values) {lead}
Process each operand, short-circuiting if needed.

## AssertionRewriter.visit_BoolOp#for:i, v in enumerate(boolop.values)/if:i/call:self.expl_stmts.append {lead}
cond is set in a prior loop iteration below

## AssertionRewriter.visit_Call#for:keyword in call.keywords/if:keyword.arg/else {trail}
**args have `arg` keywords with an .arg of None

## AssertionRewriter.visit_Starred#assign:res, expl {lead}
A Starred node can appear in a function call.

## AssertionRewriter.visit_Compare#assign:expl_call {lead}
Use pytest.assertion.util._reprcompare if that's available.

## try_makedirs {doc}
Attempt to create the given directory and sub-directories exist.

    Returns True if successful or if it already exists.
    

## try_makedirs#try/except:(FileNotFoundError, NotADirectoryError, FileExistsError)/return {lead}
One of the path components was not a directory:
- we're in a zip file
- it is a file

## try_makedirs#try/except:OSError/if:e.errno == errno.EROFS {lead}
as of now, EROFS doesn't have an equivalent OSError-subclass

## get_cache_dir {doc}
Return the cache directory to write .pyc files for the given .py file path.

## get_cache_dir#if:sys.version_info >= (3, 8) and sys.pycache_prefix/return {lead}
given:
  prefix = '/tmp/pycs'
  path = '/home/user/proj/test_app.py'
we want:
  '/tmp/pycs/home/user/proj'

## get_cache_dir#if:sys.version_info >= (3, 8) and sys.pycache_prefix/else/return {lead}
classic pycache directory
