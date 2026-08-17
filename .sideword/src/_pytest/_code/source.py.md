---
style: plain
---

## Source {doc}
An immutable object holding a source code fragment.

    When using Source(...), the source lines are deindented.
    

## Source.__hash__ {lead}
Ignore type because of https://github.com/python/mypy/issues/4266.

## Source.strip {doc}
Return new Source object with trailing and leading blank lines removed.

## Source.indent {doc}
Return a copy of the source object with all lines indented by the
        given indent-string.

## Source.getstatement {doc}
Return Source statement which contains the given linenumber
        (counted from 0).

## Source.getstatementrange {doc}
Return (start, end) tuple which spans the minimal statement region
        which containing the given lineno.

## Source.deindent {doc}
Return a new Source object deindented.

## findsource {lead}

helper functions


## getrawcode {doc}
Return code object for given function.

## get_statement_startend2#assign:values {lead}
Flatten all statements and except handlers into one lineno-list.
AST's line numbers start indexing at 1.

## get_statement_startend2#for:x in ast.walk(node)/if:isinstance(x, (ast.stmt, ast.ExceptHandler))/if:isinstance(x, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) {lead}
Before Python 3.8, the lineno of a decorated class or function pointed at the decorator.
Since Python 3.8, the lineno points to the class/def, so need to include the decorators.

## get_statement_startend2#for:x in ast.walk(node)/if:isinstance(x, (ast.stmt, ast.ExceptHandler))/for:name in ("finalbody", "orelse")/if:val/call:values.append {lead}
Treat the finally/orelse part as its own statement.

## getstatementrange_ast#if:astnode is None/with:warnings.catch_warnings() {lead}
See #4260:
Don't produce duplicate warnings when compiling source to find AST.

## getstatementrange_ast#if:end is None {lead}
We need to correct the end:
- ast-parsing strips comments
- there might be empty lines
- we might have lesser indented code blocks at the end

## getstatementrange_ast#if:end > start + 1/assign:block_finder {lead}
Make sure we don't span differently indented code blocks
by using the BlockFinder helper used which inspect.getsource() uses itself.

## getstatementrange_ast#if:end > start + 1/assign:block_finder.started {lead}
If we start with an indented line, put blockfinder to "started" mode.

## getstatementrange_ast#while:end {lead}
The end might still point to a comment or empty line, correct it.
