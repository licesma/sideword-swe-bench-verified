---
style: plain
---

## <module> {doc}
Preserve function defaults.

Preserve the default argument values of function signatures in source code
and keep them not evaluated for readability.


## get_function_def {doc}
Get FunctionDef object from living object.
    This tries to parse original code for living object and returns
    AST node for given *obj*.
    

## get_function_def#try/if:source.startswith((' ', r'\t'))/assign:module {lead}
subject is placed inside class or block.  To read its docstring,
this adds if-block before the declaration.

## get_function_def#try/except:(OSError, TypeError) {trail}
failed to load source code

## get_default_value#try/if:position.lineno == position.end_lineno/else/return {lead}
multiline value is not supported now

## update_defvalue {doc}
Update defvalue info of *obj* using type_comments.

## update_defvalue#try~1/if:lines[0].startswith((' ', r'\t'))/call:lines.insert/arg:0 {trail}
insert a dummy line to follow what get_function_def() does.

## update_defvalue#try~2/if:function.args.defaults or function.args.kw_defaults/for:i, param in enumerate(parameters)/if:param.default is param.empty/if:param.kind == param.KEYWORD_ONLY/call:kw_defaults.pop {lead}
Consume kw_defaults for kwonly args

## update_defvalue#try~2/if:function.args.defaults or function.args.kw_defaults/if:bound_method and inspect.ismethod(obj)~1/assign:cls {lead}
classmethods

## update_defvalue#try~2/if:function.args.defaults or function.args.kw_defaults/if:bound_method and inspect.ismethod(obj)~2/assign:obj.__dict__['__signature__'] {lead}
classmethods can't be assigned __signature__ attribute.

## update_defvalue#try~2/except:(AttributeError, TypeError)/pass {lead}
failed to update signature (ex. built-in or extension types)

## update_defvalue#try~2/except:NotImplementedError {trail}
failed to ast.unparse()
