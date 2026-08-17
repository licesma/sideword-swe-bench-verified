---
style: sphinx
---

## <module> {doc}
Update annotations info of living objects using type_comments.

## not_suppressed {doc}
Check given *argtypes* is suppressed type_comment or not.

## not_suppressed#if:len(argtypes) == 0 {trail}
no argtypees

## not_suppressed#if:len(argtypes) == 1 and ast_unparse(argtypes[0]) == "..." {trail}
suppressed

## not_suppressed#if:len(argtypes) == 1 and ast_unparse(argtypes[0]) == "..."/return {lead}
Note: To support multiple versions of python, this uses ``ast_unparse()`` for
comparison with Ellipsis.  Since 3.8, ast.Constant has been used to represent
Ellipsis node instead of ast.Ellipsis.

## not_suppressed#return {lead}
not suppressed

## signature_from_ast {doc}
Return a Signature object for the given *node*.

    :param bound_method: Specify *node* is a bound method or not
    

## signature_from_ast#if:bound_method and params {lead}
Remove first parameter when *obj* is bound_method

## signature_from_ast#if:not_suppressed(type_comment.argtypes) {lead}
merge type_comment into signature

## get_type_comment {doc}
Get type_comment'ed FunctionDef object from living object.

    This tries to parse original code for living object and returns
    Signature for given *obj*.
    

## get_type_comment#try/if:source.startswith((' ', r'\t'))/assign:module {lead}
subject is placed inside class or block.  To read its docstring,
this adds if-block before the declaration.

## get_type_comment#try/except:(OSError, TypeError) {trail}
failed to load source code

## get_type_comment#try/except:SyntaxError {trail}
failed to parse type_comments

## update_annotations_using_type_comments {doc}
Update annotations info of *obj* using type_comments.

## update_annotations_using_type_comments#try/except:NotImplementedError {trail}
failed to ast.unparse()
