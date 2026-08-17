---
style: plain
---

## Source {doc}
 an immutable object holding a source code fragment,
        possibly deindenting it.
    

## Source.strip {doc}
 return new source object with trailing
            and leading blank lines removed.
        

## Source.putaround {doc}
 return a copy of the source object with
            'before' and 'after' wrapped around it.
        

## Source.indent {doc}
 return a copy of the source object with
            all lines indented by the given indent-string.
        

## Source.getstatement {doc}
 return Source statement which contains the
            given linenumber (counted from 0).
        

## Source.getstatementrange {doc}
 return (start, end) tuple which spans the minimal
            statement region which containing the given lineno.
        

## Source.deindent {doc}
return a new source object deindented.

## Source.isparseable {doc}
 return True if source is parseable, heuristically
            deindenting it by default.
        

## Source.isparseable#try/call:syntax_checker {lead}
compile(source+'\n', "x", "exec")

## Source.compile {doc}
 return compiled code object. if filename is None
            invent an artificial filename which displays
            the source/line position of the caller frame.
        

## Source.compile#if:not filename or py.path.local(filename).check(file=0)/if:_genframe is None/assign:_genframe/arg:1 {trail}
the caller

## Source.compile#try/except:SyntaxError/assign:msglines {lead}
re-represent syntax errors from parsing python strings

## compile_ {lead}

public API shortcut functions


## compile_ {doc}
 compile the given source to a raw code object,
        and maintain an internal cache which allows later
        retrieval of the source code for the code object
        and any recursively created code objects.
    

## compile_#if:isinstance(source, ast.AST)/return {lead}
XXX should Source support having AST?

## compile_#assign:_genframe/arg:1 {trail}
the caller

## getfslineno {doc}
 Return source location (path, lineno) for the given object.
    If the source cannot be determined return ("", -1).

    The line number is 0-based.
    

## findsource {lead}

helper functions


## get_statement_startend2#assign:values {lead}
flatten all statements and except handlers into one lineno-list
AST's line numbers start indexing at 1

## get_statement_startend2#for:x in ast.walk(node)/if:isinstance(x, (ast.stmt, ast.ExceptHandler))/for:name in ("finalbody", "orelse")/if:val/call:values.append {lead}
treat the finally/orelse part as its own statement

## getstatementrange_ast#if:astnode is None/with:warnings.catch_warnings() {lead}
See #4260:
don't produce duplicate warnings when compiling source to find ast

## getstatementrange_ast#if:end is None {lead}
we need to correct the end:
- ast-parsing strips comments
- there might be empty lines
- we might have lesser indented code blocks at the end

## getstatementrange_ast#if:end > start + 1/assign:block_finder {lead}
make sure we don't span differently indented code blocks
by using the BlockFinder helper used which inspect.getsource() uses itself

## getstatementrange_ast#if:end > start + 1/assign:block_finder.started {lead}
if we start with an indented line, put blockfinder to "started" mode

## getstatementrange_ast#while:end {lead}
the end might still point to a comment or empty line, correct it
