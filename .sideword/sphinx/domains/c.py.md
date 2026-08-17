---
style: plain
---

## <module> {doc}
The C language domain.

## _keywords {lead}
https://en.cppreference.com/w/c/keyword

## _macroKeywords {lead}
These are only keyword'y when the corresponding headers are included.
They are used as default value for c_extra_keywords.

## _expression_bin_ops {lead}
these are ordered by preceedence

## _id_prefix#item:None {post}
Ids are used in lookup keys which are used across pickled files,
so when _max_id changes, make sure to update the ENV_VERSION.

## _simple_type_specifiers_re {lead}
bool, complex, and imaginary are macro "keywords", so they are handled separately

## ASTIdentifier {lead}
Names
\###############################################################################

## ASTIdentifier.__str__ {lead}
and this is where we finally make a difference between __str__ and the display string

## ASTIdentifier.describe_signature#call:verify_description_mode {lead}
note: slightly different signature of describe_signature due to the prefix

## ASTNestedName.describe_signature#if:mode == 'noneIsName' {lead}
just print the name part, with template args, not template params

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/if:self.rooted/raise:AssertionError {trail}
TODO

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/for:i in range(len(self.names))/if:i != 0/raise:AssertionError {trail}
TODO

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/elif:mode in ('markType', 'lastIsName', 'markName')/assign:prefix {lead}
Each element should be a pending xref targeting the complete
prefix.

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/elif:mode in ('markType', 'lastIsName', 'markName')/assign:dest {lead}
If lastIsName, then wrap all of the prefix in a desc_addname,
else append directly to signode.
TODO: also for C?
 NOTE: Breathe previously relied on the prefix being in the desc_addname node,
      so it can remove it in inner declarations.

## ASTExpression {lead}
\###############################################################################
Expressions
\###############################################################################

## ASTLiteral {lead}
Primary expressions
\###############################################################################

## ASTCharLiteral.prefix {trail}
may be None when no prefix

## ASTIdExpression.name {lead}
note: this class is basically to cast a nested name as an expression

## ASTPostfixOp {lead}
Postfix expressions
\###############################################################################

## ASTUnaryOpExpr {lead}
Unary expressions
\###############################################################################

## ASTCastExpr {lead}
Other expressions
\###############################################################################

## ASTTrailingTypeSpec {lead}
\###############################################################################
Types
\###############################################################################

## ASTFunctionParameter.get_id#return {lead}
the anchor will be our parent

## ASTParameters.describe_signature#if:mode == 'lastIsName' {lead}
only use the desc_parameterlist for the outer list, not for inner lists

## ASTDeclSpecs.outer {lead}
leftSpecs and rightSpecs are used for output
allSpecs are used for id generation TODO: remove?

## ASTArray {lead}
Declarator
\###############################################################################

## ASTDeclaratorNameParam.require_space_after_declSpecs {lead}
------------------------------------------------------------------------

## ASTDeclaratorNameBitField.require_space_after_declSpecs {lead}
------------------------------------------------------------------------

## ASTDeclaratorParen.next {post}
TODO: we assume the name and params are in inner

## ASTParenExprList {lead}
Initializer
\###############################################################################

## ASTType.describe_signature#if:mode == 'markType' {lead}
for parameters that don't really declare new names we get 'markType',
this should not be propagated, but be 'noneIsName'.

## ASTDeclaration.enumeratorScopedSymbol {lead}
set by CObject._add_enumerator_to_parent

## ASTDeclaration.describe_signature#assign:signode['is_multiline'] {lead}
The caller of the domain added a desc_signature node.
Always enable multiline:

## ASTDeclaration.describe_signature#assign:mainDeclNode {lead}
Put each line in a desc_signature_line node.

## Symbol.__copy__#raise:AssertionError {trail}
shouldn't happen

## Symbol.__deepcopy__#if:self.parent/raise:AssertionError {trail}
shouldn't happen

## Symbol.__deepcopy__#return {lead}
the domain base class makes a copy of the initial data, which is fine

## Symbol._assert_invariants#if:not self.parent/assert:not self.declaration {lead}
parent == None means global scope, so declaration means a parent

## Symbol.siblingAbove {lead}
declarations in a single directive are linked together

## Symbol._children {lead}
Remember to modify Symbol.remove if modifications to the parent change.

## Symbol.__init__#if:self.parent {lead}
note: _children includes _anonChildren

## Symbol.__init__#call:self._add_function_params {lead}
Do symbol addition after self._children has been initialised.

## Symbol._fill_empty#call:self._add_function_params {lead}
and symbol addition should be done as well

## Symbol._add_function_params#if:Symbol.debug_lookup~1 {post}
Note: we may be called from _fill_empty, so the symbols we want
      to add may actually already be present (as empty symbols).

## Symbol._add_function_params#if:self.declaration is not None and self.declaration.function_params is not None {lead}
add symbols for function parameters, if any

## Symbol._add_function_params#if:self.declaration is not None and self.declaration.function_params is not None/for:p in self.declaration.function_params/assign:decl {lead}
(comparing to the template params: we have checked that we are a declaration)

## Symbol.get_lookup_key#assign:symbols {lead}
The pickle files for the environment and for each document are distinct.
The environment has all the symbols, but the documents has xrefs that
must know their scope. A lookup key is essentially a specification of
how to find a specific symbol.

## Symbol.get_lookup_key#for:s in symbols/if:s.declaration is not None/call:key.append {lead}
TODO: do we need the ID?

## Symbol._find_first_named_symbol#if:Symbol.debug_lookup {lead}
TODO: further simplification from C++ to C

## Symbol._find_named_symbols#if:Symbol.debug_lookup~1 {lead}
TODO: further simplification from C++ to C

## Symbol._symbol_lookup#if:Symbol.debug_lookup~1 {lead}
TODO: further simplification from C++ to C
ancestorLookupType: if not None, specifies the target type of the lookup

## Symbol._symbol_lookup#assign:parentSymbol {lead}
find the right starting point for lookup

## Symbol._symbol_lookup#if:ancestorLookupType is not None/assign:firstName {lead}
walk up until we find the first identifier

## Symbol._symbol_lookup#for:ident in names[:-1] {lead}
and now the actual lookup

## Symbol._symbol_lookup#for:ident in names[:-1]/assign:matchSelf {lead}
We have now matched part of a nested name, and need to match more
so even if we should matchSelf before, we definitely shouldn't
even more. (see also issue #2666)

## Symbol._symbol_lookup#assign:ident {lead}
handle the last name

## Symbol._add_symbols#returns {post}
TODO: further simplification from C++ to C
Used for adding a whole path of symbols, where the last may or may not
be an actual declaration.

## Symbol._add_symbols#assert:lookupResult is not None {trail}
we create symbols all the way, so that can't happen

## Symbol._add_symbols#if:not declaration/return {lead}
good, just a scope creation
TODO: what if we have more than one symbol?

## Symbol._add_symbols.makeCandSymbol {lead~1}
With partial builds we may start with a large symbol tree stripped of declarations.
Essentially any combination of noDecl, withDecl, and dupDecls seems possible.
TODO: make partial builds fully work. What should happen when the primary symbol gets
 deleted, and other duplicates exist? The full document should probably be rebuild.

## Symbol._add_symbols.makeCandSymbol {lead~2}
First check if one of those with a declaration matches.
If it's a function, we need to compare IDs,
otherwise there should be only one symbol with a declaration.

## Symbol._add_symbols.handleDuplicateDeclaration#assign:candSymbol.isRedeclaration {lead}
Redeclaration of the same symbol.
Let the new one be there, but raise an error to the client
so it can use the real symbol as subscope.
This will probably result in a duplicate id warning.

## Symbol._add_symbols#if:len(withDecl) == 0/else/if:declaration.objectType != "function"/call:handleDuplicateDeclaration/arg:withDecl[0] {post}
(not reachable)

## Symbol._add_symbols#if:len(withDecl) == 0/else/assign:candId {lead}
a function, so compare IDs

## Symbol._add_symbols#if:len(withDecl) == 0/else/for:symbol in withDecl/if:candId == oldId/call:handleDuplicateDeclaration/arg:symbol {post}
(not reachable)

## Symbol._add_symbols#if:len(withDecl) == 0/else/for:symbol in withDecl {post}
no candidate symbol found with matching ID

## Symbol._add_symbols#if:len(noDecl) == 0 {lead}
if there is an empty symbol, fill that one

## Symbol._add_symbols#if:len(noDecl) == 0/else/assign:symbol {lead}
assert len(noDecl) == 1
TODO: enable assertion when we at some point find out how to do cleanup
for now, just take the first one, it should work fine ... right?

## Symbol._add_symbols#if:len(noDecl) == 0/else/call:symbol._fill_empty {lead}
If someone first opened the scope, and then later
declares it, e.g,
.. namespace:: Test
.. namespace:: nullptr
.. class:: Test

## Symbol.merge_with#for:otherChild in other._children/if:ourChild is None/call:self._children.append {lead}
TODO: hmm, should we prune by docnames?

## Symbol.merge_with#for:otherChild in other._children/if:otherChild.declaration and otherChild.docname in docnames/if:not ourChild.declaration/else/pass {lead}
Both have declarations, and in the same docname.
This can apparently happen, it should be safe to
just ignore it, right?

## Symbol.find_declaration#if:Symbol.debug_lookup~1 {lead}
templateShorthand: missing template parameter lists for templates is ok

## DefinitionParser._parse_literal#call:self.skip_ws {lead}
-> integer-literal
 | character-literal
 | floating-literal
 | string-literal
 | boolean-literal -> "false" | "true"

## DefinitionParser._parse_literal#if:self.match(char_literal_re) {lead}
character-literal

## DefinitionParser._parse_literal#if:self.match(char_literal_re)/assign:prefix/arg:1 {trail}
may be None when no prefix

## DefinitionParser._parse_paren_expression#if:self.current_char != '(' {lead}
"(" expression ")"

## DefinitionParser._parse_primary_expression#call:self.skip_ws {lead}
literal
"(" expression ")"
id-expression -> we parse this with _parse_nested_name

## DefinitionParser._parse_initializer_list#call:self.skip_ws {lead}
Parse open and close with the actual initializer-list in between
-> initializer-clause '...'[opt]
 | initializer-list ',' initializer-clause '...'[opt]
TODO: designators

## DefinitionParser._parse_paren_expression_list#assign:exprs, trailingComma {lead}
-> '(' expression-list ')'
though, we relax it to also allow empty parens
as it's needed in some cases

expression-list
-> initializer-list

## DefinitionParser._parse_braced_init_list#assign:exprs, trailingComma {lead}
-> '{' initializer-list ','[opt] '}'
 | '{' '}'

## DefinitionParser._parse_postfix_expression#param:self {post}
-> primary
 | postfix "[" expression "]"
 | postfix "[" braced-init-list [opt] "]"
 | postfix "(" expression-list [opt] ")"
 | postfix "." id-expression  // taken care of in primary by nested name
 | postfix "->" id-expression
 | postfix "++"
 | postfix "--"

## DefinitionParser._parse_postfix_expression#assign:postFixes {lead}
and now parse postfixes

## DefinitionParser._parse_postfix_expression#while:True/if:self.skip_string('->')/if:self.skip_string('*')/assign:self.pos {lead}
don't steal the arrow

## DefinitionParser._parse_unary_expression#call:self.skip_ws {lead}
-> postfix
 | "++" cast
 | "--" cast
 | unary-operator cast -> (* | & | + | - | ! | ~) cast
The rest:
 | "sizeof" unary
 | "sizeof" "(" type-id ")"
 | "alignof" "(" type-id ")"

## DefinitionParser._parse_unary_expression#for:op in _expression_unary_ops/if:op[0] in 'cn' {lead}
TODO: hmm, should we be able to backtrack here?

## DefinitionParser._parse_cast_expression#assign:pos {lead}
-> unary  | "(" type-id ")" cast

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr {lead}
logical-or     = logical-and      ||
logical-and    = inclusive-or     &&
inclusive-or   = exclusive-or     |
exclusive-or   = and              ^
and            = equality         &
equality       = relational       ==, !=
relational     = shift            <, >, <=, >=
shift          = additive         <<, >>
additive       = multiplicative   +, -
multiplicative = pm               *, /, %
pm             = cast             .*, ->*

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr#while:True/for:op in _expression_bin_ops[opId]/if:op == '&' and self.current_char == '&'/assign:self.pos {lead}
don't split the && 'token'

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr#while:True/for:op in _expression_bin_ops[opId]/if:op == '&' and self.current_char == '&'/break {lead}
and btw. && has lower precedence, so we are done

## DefinitionParser._parse_conditional_expression_tail#return {lead}
-> "?" expression ":" assignment-expression

## DefinitionParser._parse_assignment_expression#assign:exprs {lead}
-> conditional-expression
 | logical-or-expression assignment-operator initializer-clause
-> conditional-expression ->
    logical-or-expression
  | logical-or-expression "?" expression ":" assignment-expression
  | logical-or-expression assignment-operator initializer-clause

## DefinitionParser._parse_assignment_expression#while:True {lead}
TODO: handle ternary with _parse_conditional_expression_tail

## DefinitionParser._parse_constant_expression#assign:orExpr {lead}
-> conditional-expression

## DefinitionParser._parse_constant_expression#return {lead}
TODO: use _parse_conditional_expression_tail

## DefinitionParser._parse_expression#return {lead}
-> assignment-expression
 | expression "," assignment-expression
TODO: actually parse the second production

## DefinitionParser._parse_expression_fallback#param:allow {post}
Stupidly "parse" an expression.
'end' should be a list of characters which ends the expression.

## DefinitionParser._parse_expression_fallback#assign:prevPos {lead}
first try to use the provided parser

## DefinitionParser._parse_expression_fallback#try/except:DefinitionError/if:not allow or not self.allowFallbackExpressionParsing {lead}
some places (e.g., template parameters) we really don't want to use fallback,
and for testing we may want to globally disable it

## DefinitionParser._parse_expression_fallback#assert:end is not None {lead}
and then the fallback scanning

## DefinitionParser._parse_expression_fallback#if:self.match(_string_re)/else/assign:brackets {lead}
TODO: add handling of more bracket-like things, and quote handling

## DefinitionParser._parse_nested_name#while:1/if:identifier in _keywords {lead}
make sure there isn't a keyword

## DefinitionParser._parse_trailing_type_spec#call:self.skip_ws~1 {lead}
fundamental types, https://en.cppreference.com/w/c/language/type
and extensions

## DefinitionParser._parse_trailing_type_spec#assign:prefix {lead}
prefixed

## DefinitionParser._parse_parameters#if:not self.skip_string(')')/while:1/assign:arg {lead}
note: it seems that function arguments can always be named,
even in function pointers and similar.

## DefinitionParser._parse_parameters#if:not self.skip_string(')')/while:1/call:args.append {lead}
TODO: parse default parameters # TODO: didn't we just do that?

## DefinitionParser._parse_decl_specs_simple {doc}
Just parse the simple ones.

## DefinitionParser._parse_decl_specs_simple#while:1 {trail}
accept any permutation of a subset of some decl-specs

## DefinitionParser._parse_declarator_name_suffix#if:named == 'single' {lead}
now we should parse the name, and then suffixes

## DefinitionParser._parse_declarator_name_suffix#if:param is None and len(arrayOps) == 0/if:named and paramMode == 'type' and typed {lead}
perhaps a bit-field

## DefinitionParser._parse_declarator#if:paramMode not in ('type', 'function') {lead}
'typed' here means 'parse return type stuff'

## DefinitionParser._parse_declarator#if:typed and self.current_char == '(' {trail}
note: peeking, not skipping

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/assign:pos {lead}
maybe this is the beginning of params, try that first,
otherwise assume it's noptr->declarator > ( ptr-declarator )

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/try/assign:res {lead}
assume this is params

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/try/except:DefinitionError/try/assign:inner {lead}
TODO: hmm, if there is a name, it must be in inner, right?
TODO: hmm, if there must be parameters, they must b
inside, right?

## DefinitionParser._parse_initializer#if:outer == 'member'/elif:outer is None {trail}
function parameter

## DefinitionParser._parse_type {doc}

        named=False|'single'|True: 'single' is e.g., for function objects which
        doesn't need to name the arguments, but otherwise is a single name
        

## DefinitionParser._parse_type#if:outer {trail}
always named

## DefinitionParser._parse_type#if:outer == 'type'/assign:prevErrors {lead}
We allow type objects to just be a name.

## DefinitionParser._parse_type#if:outer == 'type'/try {lead}
first try without the type

## DefinitionParser._parse_type#if:outer == 'type'/try/except:DefinitionError/try/except:DefinitionError/if:True {lead}
Retain the else branch for easier debugging.
TODO: it would be nice to save the previous stacktrace
      and output it here.

## DefinitionParser._parse_type#if:outer == 'type'/try/except:DefinitionError/try/except:DefinitionError/if:True/else/assign:self.pos {lead}
For testing purposes.
do it again to get the proper traceback (how do you
reliably save a traceback when an exception is
constructed?)

## DefinitionParser._parse_type#if:outer == 'type'/else/if:outer == 'member' {trail}
i.e., member

## DefinitionParser._parse_macro#while:1/call:self.skip_ws~2 {lead}
Allow named variadic args:
https://gcc.gnu.org/onlinedocs/cpp/Variadic-Macros.html

## DefinitionParser.parse_xref_object#call:self.skip_ws {lead}
if there are '()' left, just skip them

## CObject {doc}

    Description of a C language object.
    

## CObject._add_enumerator_to_parent#assign:symbol {lead}
find the parent, if it exists && is an enum
                 then add the name to the parent scope

## CObject._add_enumerator_to_parent#if:parentSymbol.parent is None/return {lead}
TODO: we could warn, but it is somewhat equivalent to
enumeratorss, without the enum

## CObject._add_enumerator_to_parent#if:parentSymbol.parent is None/return {trail}
no parent

## CObject._add_enumerator_to_parent#if:parentDecl is None/return {lead}
the parent is not explicitly declared
TODO: we could warn, but?

## CObject._add_enumerator_to_parent#if:parentDecl.objectType != 'enum'/return {lead}
TODO: maybe issue a warning, enumerators in non-enums is weird,
but it is somewhat equivalent to enumeratorss, without the enum

## CObject._add_enumerator_to_parent#if:s is not None/return {lead}
something is already declared with that name

## CObject.add_target_and_index#assign:ids~2 {lead}
let's keep the newest first

## CObject.add_target_and_index#assert:newestId {trail}
shouldn't be None

## CObject.add_target_and_index#if:newestId not in self.state.document.ids/assert:newestId {lead}
always add the newest id

## CObject.add_target_and_index#if:newestId not in self.state.document.ids/for:id in ids[1:] {lead}
only add compatibility ids when there are no conflicts

## CObject.add_target_and_index#if:newestId not in self.state.document.ids/for:id in ids[1:]/if:not id {trail}
is None when the element didn't exist in that version

## CObject.run#assign:env {trail}
from ObjectDescription.run

## CObject.run#assign:env.temp_data['c:last_symbol'] {lead}
When multiple declarations are made in the same directive
they need to know about each other to provide symbol lookup for function parameters.
We use last_symbol to store the latest added declaration in a directive.

## CObject.handle_signature#try~1/except:DefinitionError/assign:name {lead}
It is easier to assume some phony name than handling the error in
the possibly inner declarations.

## CObject.handle_signature#try~2/assert:symbol.siblingAbove is None {lead}
append the new declaration to the sibling list

## CObject.handle_signature#try~2/except:_DuplicateSymbolError/assign:self.env.temp_data['c:last_symbol'] {lead}
Assume we are actually in the old symbol,
instead of the newly created duplicate.

## CObject.handle_signature#assign:options {lead}
note: handle_signature may be called multiple time per directive,
if it has multiple signatures, so don't mess with the original options.

## CMemberObject.display_object_type#assert:self.objtype in ('member', 'var') {lead}
the distinction between var and member is only cosmetic

## CNamespaceObject {doc}

    This directive is just to tell Sphinx that we're documenting stuff in
    namespace foo.
    

## AliasTransform._render_symbol#if:recurse/if:skipThis/else/assign:desc['objtype'] {lead}
'desctype' is a backwards compatible attribute

## AliasTransform.apply#for:node in self.document.findall(AliasNode)/if:name is None/assign:signode~1 {lead}
could not be parsed, so stop here

## AliasTransform.apply#for:node in self.document.findall(AliasNode)/assert:parentSymbol {trail}
should be there

## AliasTransform.apply#for:node in self.document.findall(AliasNode)/if:not node.aliasOptions['noroot'] and s.declaration is None {lead}
Declarations like .. var:: int Missing::var
may introduce symbols without declarations.
But if we skip the root then it is ok to start recursion from it.

## CAliasObject.run {doc}

        On purpose this doesn't call the ObjectDescription version, but is based on it.
        Each alias signature may expand into multiple real signatures if 'noroot'.
        The code is therefore based on the ObjectDescription version.
        

## CAliasObject.run#assign:node['objtype'] {lead}
'desctype' is a backwards compatible attribute

## CXRefRole.process_link#if:not has_explicit_title~1/assign:title {lead}
major hax: replace anon names via simple string manipulation.
Can this actually fail?

## CXRefRole.process_link#if:not has_explicit_title~2/assign:target/arg:'~' {trail}
only has a meaning for the title

## CXRefRole.process_link#if:not has_explicit_title~2/if:title[0:1] == '~' {lead}
if the first character is a tilde, don't display the module/class
parts of the contents

## CExprRole.class_type {lead}
render the expression as inline code

## CExprRole.__init__#if:asCode/else/assign:self.class_type {lead}
render the expression as inline text

## CExprRole.run#try {lead}
attempt to mimic XRefRole classes, except that...

## CExprRole.run#try/except:DefinitionError/return {lead}
see below

## CExprRole.run#assign:signode {lead}
...most if not all of these classes should really apply to the individual references,
not the container node

## CDomain {doc}
C language domain.

## CDomain.object_types#key:member {lead}
'identifier' is the one used for xrefs generated in signatures, not in roles

## CDomain.object_types#key:functionParam {lead}
generated object types

## CDomain.directives#key:namespace {lead}
scope control

## CDomain.directives#key:alias {lead}
other

## CDomain.initial_data#key:objects {trail}
fullname -> docname, node_id, objtype

## CDomain.merge_domaindata#for:fullname, (fn, id_, objtype) in otherdata['objects'].items()/if:fn in docnames/if:fullname not in ourObjects {post}
no need to warn on duplicates, the symbol merge already does that

## CDomain._resolve_xref_inner#if:parentKey/assert:parentSymbol {trail}
should be there

## CDomain._resolve_xref_inner#assign:declaration {lead}
TODO: check role type vs. object type
