---
style: plain
---

## <module> {doc}
The C++ language domain.

## _keywords {lead}
see https://en.cppreference.com/w/cpp/keyword

## _id_prefix#item:None {post}
Ids are used in lookup keys which are used across pickled files,
so when _max_id changes, make sure to update the ENV_VERSION.

## _id_fundamental_v1 {lead}
------------------------------------------------------------------------------
Id v1 constants
------------------------------------------------------------------------------

## _id_operator_v1#key:~ {lead}
the arguments will make the difference between unary and binary
'+(unary)' : 'ps',
'-(unary)' : 'ng',
'&(unary)' : 'ad',
'*(unary)' : 'de',

## _id_fundamental_v2 {lead}
------------------------------------------------------------------------------
Id v > 1 constants
------------------------------------------------------------------------------

## _id_fundamental_v2#key:void {lead}
not all of these are actually parsed as fundamental types, TODO: do that

## _id_operator_v2#key:~ {lead}
the arguments will make the difference between unary and binary
in operator definitions
'+(unary)' : 'ps',
'-(unary)' : 'ng',
'&(unary)' : 'ad',
'*(unary)' : 'de',

## _id_operator_v2#key:.* {trail}
this one is not overloadable, but we need it for expressions

## _expression_bin_ops {lead}
these are ordered by preceedence

## ASTIdentifier {lead}
Names
\###############################################################################

## ASTIdentifier.get_id#if:self.identifier == "std"/elif:self.identifier[0] == "~"/return {lead}
a destructor, just use an arbitrary version of dtors

## ASTIdentifier.__str__ {lead}
and this is where we finally make a difference between __str__ and the display string

## ASTIdentifier.describe_signature#if:mode == 'markType'/elif:mode == 'udl'/assert:len(prefix) == 0 {lead}
the target is 'operator""id' instead of just 'id'

## ASTNestedName.describe_signature#if:mode == 'noneIsName' {lead}
just print the name part, with template args, not template params

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/if:self.rooted/raise:AssertionError {trail}
TODO

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/for:i in range(len(self.names))/if:i != 0/raise:AssertionError {trail}
TODO

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/for:i in range(len(self.names))/if:self.templates[i]/raise:AssertionError {trail}
TODO

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/elif:mode in ('markType', 'lastIsName', 'markName')/assign:templateParams {lead}
Each element should be a pending xref targeting the complete
prefix. however, only the identifier part should be a link, such
that template args can be a link as well.
For 'lastIsName' we should also prepend template parameter lists.

## ASTNestedName.describe_signature#if:mode == 'noneIsName'/elif:mode in ('markType', 'lastIsName', 'markName')/assign:dest {lead}
If lastIsName, then wrap all of the prefix in a desc_addname,
else append directly to signode.
NOTE: Breathe previously relied on the prefix being in the desc_addname node,
      so it can remove it in inner declarations.

## ASTExpression {lead}
\###############################################################################
Expressions
\###############################################################################

## ASTLiteral {lead}
Primary expressions
\###############################################################################

## ASTNumberLiteral.get_id#return {lead}
TODO: floats should be mangled by writing the hex of the binary representation

## ASTStringLiteral.get_id#return {lead}
note: the length is not really correct with escaping

## ASTCharLiteral.prefix {trail}
may be None when no prefix

## ASTCharLiteral.get_id#return {lead}
TODO: the ID should be have L E around it

## ASTUserDefinedLiteral.get_id#return {lead}
mangle as if it was a function call: ident(literal)

## ASTThisLiteral {lead}
\###############################################################################

## ASTFoldExpr.get_id#assign:res {lead}
https://github.com/itanium-cxx-abi/cxx-abi/pull/67

## ASTFoldExpr.get_id#if:self.leftExpr is None {trail}
(... op expr)

## ASTFoldExpr.get_id#if:self.leftExpr is None/elif:self.rightExpr is None {trail}
(expr op ...)

## ASTFoldExpr.get_id#if:self.leftExpr is None/else {trail}
(expr op ... op expr)

## ASTFoldExpr.get_id#if:self.leftExpr is None/else/call:res.append {lead}
we don't check where the parameter pack is,
we just always call this a binary left fold

## ASTIdExpression.name {lead}
note: this class is basically to cast a nested name as an expression

## ASTPostfixOp {lead}
Postfix expressions
\###############################################################################

## ASTUnaryOpExpr {lead}
Unary expressions
\###############################################################################

## ASTNewExpr._stringify#if:self.isNewTypeId {lead}
TODO: placement

## ASTNewExpr.get_id#assign:res {lead}
the array part will be in the type mangling, so na is not used

## ASTNewExpr.get_id#call:res.append~1 {lead}
TODO: placement

## ASTNewExpr.describe_signature#if:self.isNewTypeId {lead}
TODO: placement

## ASTCastExpr {lead}
Other expressions
\###############################################################################

## ASTAssignmentExpr.get_id#assign:res {lead}
we end up generating the ID from left to right, instead of right to left

## ASTOperator {lead~1}
\###############################################################################
Types
\###############################################################################

## ASTOperator {lead~2}
Things for ASTNestedName
\###############################################################################

## ASTOperator._describe_identifier {doc}
Render the prefix into signode, and the last part into identnode.

## ASTOperator.describe_signature#if:mode == 'lastIsName'/elif:mode == 'markType'/assign:container {lead}
Render the identifier part, but collapse it into a string
and make that the a link to this operator.
E.g., if it is 'operator SomeType', then 'SomeType' becomes
a link to the operator, not to 'SomeType'.

## ASTTrailingTypeSpec {lead}
Main part of declarations
\###############################################################################

## ASTTrailingTypeSpecFundamental.canonNames {lead}
the canonical name list is for ID lookup

## ASTFunctionParameter.get_id#if:symbol {lead}
this is not part of the normal name mangling in C++

## ASTFunctionParameter.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTFunctionParameter.get_id#if:self.ellipsis {lead}
else, do the usual

## ASTParametersQualifiers.describe_signature#if:mode == 'lastIsName' {lead}
only use the desc_parameterlist for the outer list, not for inner lists

## ASTDeclSpecs.outer {lead}
leftSpecs and rightSpecs are used for output
allSpecs are used for id generation

## ASTArray {lead}
Declarator
\###############################################################################

## ASTDeclaratorNameParamQual.get_modifiers_id {lead}
only the modifiers for a function, e.g.,

## ASTDeclaratorNameParamQual.get_modifiers_id#if:self.paramQual {lead}
cv-qualifiers

## ASTDeclaratorNameParamQual.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorNameParamQual.get_ptr_suffix_id {trail}
only the array specifiers

## ASTDeclaratorNameParamQual.get_type_id#call:res.append {lead}
TODO: can we actually have both array ops and paramQual?

## ASTDeclaratorNameParamQual.require_space_after_declSpecs {lead}
------------------------------------------------------------------------

## ASTDeclaratorNameBitField.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorNameBitField.get_ptr_suffix_id {trail}
only the array specifiers

## ASTDeclaratorNameBitField.require_space_after_declSpecs {lead}
------------------------------------------------------------------------

## ASTDeclaratorPtr.get_type_id#assign:res {lead}
ReturnType *next, so we are part of the return type of 'next

## ASTDeclaratorRef.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorRef.get_type_id#return {lead}
ReturnType &next, so we are part of the return type of 'next

## ASTDeclaratorParamPack.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorParamPack.get_type_id#return {lead}
ReturnType... next, so we are part of the return type of 'next

## ASTDeclaratorMemPtr.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorMemPtr.get_type_id#assign:nextReturnTypeId~1 {lead}
ReturnType name::* next, so we are part of the return type of next

## ASTDeclaratorParen.next {post}
TODO: we assume the name, params, and qualifiers are in inner

## ASTDeclaratorParen.get_param_id {trail}
only the parameters (if any)

## ASTDeclaratorParen.get_ptr_suffix_id#if:version == 1/raise:NoOldIdError {trail}
TODO: was this implemented before?

## ASTDeclaratorParen.get_type_id#assign:nextId {lead}
ReturnType (inner)next, so 'inner' returns everything outside

## ASTPackExpansionExpr {lead}
Type and initializer stuff
\#############################################################################################

## ASTType.get_id#if:version == 1/if:objectType {trail}
needs the name

## ASTType.get_id#if:version == 1/if:objectType/if:objectType == 'function' {trail}
also modifiers

## ASTType.get_id#if:version == 1/if:objectType/if:objectType == 'function'/elif:objectType == 'type' {trail}
just the name

## ASTType.get_id#if:version == 1/if:objectType/else {trail}
only type encoding

## ASTType.get_id#assign:res {lead}
other versions

## ASTType.get_id#if:objectType {trail}
needs the name

## ASTType.get_id#if:objectType/if:objectType == 'function' {trail}
also modifiers

## ASTType.get_id#if:objectType/if:objectType == 'function'/if:version >= 4/assign:templ {lead}
with templates we need to mangle the return type in as well

## ASTType.get_id#if:objectType/if:objectType == 'function'/elif:objectType == 'type' {trail}
just the name

## ASTType.get_id#if:objectType/else {trail}
only type encoding

## ASTType.get_id#if:objectType/else/assign:returnTypeId {lead}
the 'returnType' of a non-function type is simply just the last
type, i.e., for 'int*' it is 'int'

## ASTType.describe_signature#if:mode == 'markType' {lead}
for parameters that don't really declare new names we get 'markType',
this should not be propagated, but be 'noneIsName'.

## ASTTemplateParamConstrainedTypeWithInit.get_id#assert:version >= 2 {lead}
this is not part of the normal name mangling in C++

## ASTTemplateParamConstrainedTypeWithInit.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTConcept {lead}
Other declarations
\#############################################################################################

## ASTEnum.describe_signature#call:self.attrs.describe_signature {lead}
self.scoped has been done by the CPPEnumObject

## ASTTemplateParam {lead~1}
\###############################################################################
Templates
\###############################################################################

## ASTTemplateParam {lead~2}
Parameters
\###############################################################################

## ASTTemplateKeyParamPackIdDefault.get_id#assign:res {lead}
this is not part of the normal name mangling in C++

## ASTTemplateKeyParamPackIdDefault.get_id#if:self.parameterPack/else/call:res.append/arg:'0' {trail}
we need to put something

## ASTTemplateParamType.get_id#assert:version >= 2 {lead}
this is not part of the normal name mangling in C++

## ASTTemplateParamType.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTTemplateParamTemplateType.get_id#if:symbol {lead}
this is not part of the normal name mangling in C++

## ASTTemplateParamTemplateType.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTTemplateParamNonType.get_id#if:symbol {lead}
this is not part of the normal name mangling in C++

## ASTTemplateParamNonType.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTTemplateIntroductionParameter {lead}
Template introducers
\###############################################################################

## ASTTemplateIntroductionParameter.get_id#if:symbol {lead}
this is not part of the normal name mangling in C++

## ASTTemplateIntroductionParameter.get_id#if:symbol/return {lead}
the anchor will be our parent

## ASTTemplateIntroductionParameter.get_id#if:symbol/else/if:self.parameterPack/else/return {trail}
we need to put something

## ASTTemplateIntroductionParameter.get_id_as_arg#assign:res {lead}
used for the implicit requires clause

## ASTTemplateIntroduction.get_id#assign:res {lead}
first do the same as a normal template parameter list

## ASTTemplateIntroduction.get_id#call:res.append~3 {lead}
let's use X expr E, which is otherwise for constant template args

## ASTTemplateIntroduction.describe_signature_as_introducer#assign:signode~1 {lead}
Note: 'lineSpec' has no effect on template introductions.

## ASTTemplateDeclarationPrefix {lead}
\###############################################################################

## ASTTemplateDeclarationPrefix.templates {lead}
templates is None means it's an explicit instantiation of a variable

## ASTTemplateDeclarationPrefix.get_requires_clause_in_last#return {trail}
which may be None

## ASTTemplateDeclarationPrefix.get_id_except_requires_clause_in_last#assign:res {lead}
This is not part of the Itanium ABI mangling system.

## ASTDeclaration {lead}
\###############################################################################
\###############################################################################

## ASTDeclaration.enumeratorScopedSymbol {lead}
set by CPPObject._add_enumerator_to_parent

## ASTDeclaration.get_id#if:self.objectType == 'enumerator' and self.enumeratorScopedSymbol {lead}
version >= 2

## ASTDeclaration.get_id#if:self.templatePrefix is not None {lead}
(See also https://github.com/sphinx-doc/sphinx/pull/10286#issuecomment-1168102147)
The first implementation of requires clauses only supported a single clause after the
template prefix, and no trailing clause. It put the ID after the template parameter
list, i.e.,
   "I" + template_parameter_list_id + "E" + "IQ" + requires_clause_id + "E"
but the second implementation associates the requires clause with each list, i.e.,
   "I" + template_parameter_list_id + "IQ" + requires_clause_id + "E" + "E"
To avoid making a new ID version, we make an exception for the last requires clause
in the template prefix, and still put it in the end.
As we now support trailing requires clauses we add that as if it was a conjunction.

## ASTDeclaration.get_id#if:requiresClauseInLast or self.trailingRequiresClause/if:requiresClauseInLast and self.trailingRequiresClause/call:res.append {lead}
make a conjunction of them

## ASTDeclaration.describe_signature#assign:signode['is_multiline'] {lead}
The caller of the domain added a desc_signature node.
Always enable multiline:

## ASTDeclaration.describe_signature#assign:mainDeclNode {lead}
Put each line in a desc_signature_line node.

## _is_specialization#if:len(templateParams.params) != len(templateArgs.args) {lead}
Checks if `templateArgs` does not exactly match `templateParams`.
the names of the template parameters must be given exactly as args
and params that are packs must in the args be the name expanded

## _is_specialization#if:len(templateParams.params) == 0 {lead}
having no template params and no arguments is also a specialization

## _is_specialization#for:i in range(len(templateParams.params))/assign:paramName {lead}
TODO: doing this by string manipulation is probably not the most efficient

## Symbol.debug_lookup {trail}
overridden by the corresponding config value

## Symbol.debug_show_tree {trail}
overridden by the corresponding config value

## Symbol.__copy__#raise:AssertionError {trail}
shouldn't happen

## Symbol.__deepcopy__#if:self.parent/raise:AssertionError {trail}
shouldn't happen

## Symbol.__deepcopy__#return {lead}
the domain base class makes a copy of the initial data, which is fine

## Symbol._assert_invariants#if:not self.parent/assert:not self.identOrOp {lead}
parent == None means global scope, so declaration means a parent

## Symbol.siblingAbove {lead}
declarations in a single directive are linked together

## Symbol.__init__#if:templateArgs is not None and not _is_specialization(templateParams, templateArgs) {lead}
Ensure the same symbol for `A` is created for:

    .. cpp:class:: template <typename T> class A

and

    .. cpp:function:: template <typename T> int A<T>::foo()

## Symbol.templateParams {trail}
template<templateParams>

## Symbol.templateArgs {trail}
identifier<templateArgs>

## Symbol._children {lead}
Remember to modify Symbol.remove if modifications to the parent change.

## Symbol.__init__#if:self.parent {lead}
note: _children includes _anonChildren

## Symbol.__init__#call:self._add_template_and_function_params {lead}
Do symbol addition after self._children has been initialised.

## Symbol._fill_empty#call:self._add_template_and_function_params {lead}
and symbol addition should be done as well

## Symbol._add_template_and_function_params#if:Symbol.debug_lookup~1 {post}
Note: we may be called from _fill_empty, so the symbols we want
      to add may actually already be present (as empty symbols).

## Symbol._add_template_and_function_params#if:self.templateParams {lead}
add symbols for the template params

## Symbol._add_template_and_function_params#if:self.templateParams/for:tp in self.templateParams.params/if:self.declaration {lead}
only add a declaration if we our self are from a declaration

## Symbol._add_template_and_function_params#if:self.declaration is not None and self.declaration.function_params is not None {lead}
add symbols for function parameters, if any

## Symbol._add_template_and_function_params#if:self.declaration is not None and self.declaration.function_params is not None/for:fp in self.declaration.function_params/assign:decl {lead}
(comparing to the template params: we have checked that we are a declaration)

## Symbol.get_lookup_key#assign:symbols {lead}
The pickle files for the environment and for each document are distinct.
The environment has all the symbols, but the documents has xrefs that
must know their scope. A lookup key is essentially a specification of
how to find a specific symbol.

## Symbol._find_named_symbols#if:correctPrimaryTemplateArgs/if:templateParams is not None and templateArgs is not None/if:not _is_specialization(templateParams, templateArgs) {lead}
If both are given, but it's not a specialization, then do lookup as if
there is no argument list.
For example: template<typename T> int A<T>::var;

## Symbol._find_named_symbols.matches#if:(s.templateParams is None) != (templateParams is None)/if:templateParams is not None/return {lead}
we query with params, they must match params

## Symbol._find_named_symbols.matches#if:(s.templateParams is None) != (templateParams is None)/if:not templateShorthand/return {lead}
we don't query with params, and we do care about them

## Symbol._find_named_symbols.matches#if:templateParams/if:str(s.templateParams) != str(templateParams) {lead}
TODO: do better comparison

## Symbol._find_named_symbols.matches#if:s.templateArgs/if:str(s.templateArgs) != str(templateArgs) {lead}
TODO: do better comparison

## Symbol._symbol_lookup#if:Symbol.debug_lookup~1 {lead}
ancestorLookupType: if not None, specifies the target type of the lookup

## Symbol._symbol_lookup#if:strictTemplateParamArgLists/assert:nestedName.num_templates() == len(templateDecls) or nestedName.num_templates() + 1 == len(templateDecls) {lead}
Each template argument list must have a template parameter list.
But to declare a template there must be an additional template parameter list.

## Symbol._symbol_lookup#assign:parentSymbol {lead}
find the right starting point for lookup

## Symbol._symbol_lookup#if:ancestorLookupType is not None/assign:firstName {lead}
walk up until we find the first identifier

## Symbol._symbol_lookup#if:ancestorLookupType is not None/if:not firstName.is_operator()/while:parentSymbol.parent/if:parentSymbol.find_identifier(firstName.identOrOp, matchSelf=matchSelf, recurseInAnon=recurseInAnon, searchInSiblings=searchInSiblings)/if:len(names) == 1 and ancestorLookupType == 'class' and matchSelf and parentSymbol.parent and parentSymbol.parent.identOrOp == firstName.identOrOp {lead}
if we are in the scope of a constructor but wants to
reference the class we need to walk one extra up

## Symbol._symbol_lookup#assign:iTemplateDecl {lead}
and now the actual lookup

## Symbol._symbol_lookup#for:name in names[:-1]/if:strictTemplateParamArgLists/if:templateArgs {lead}
there must be a parameter list

## Symbol._symbol_lookup#for:name in names[:-1]/if:strictTemplateParamArgLists/else/if:templateArgs and iTemplateDecl < len(templateDecls) {lead}
take the next template parameter list if there is one
otherwise it's ok

## Symbol._symbol_lookup#for:name in names[:-1]/assign:matchSelf {lead}
We have now matched part of a nested name, and need to match more
so even if we should matchSelf before, we definitely shouldn't
even more. (see also issue #2666)

## Symbol._symbol_lookup#assign:name {lead}
handle the last name

## Symbol._add_symbols#param:declaration {post}
Used for adding a whole path of symbols, where the last may or may not
be an actual declaration.

## Symbol._add_symbols#assert:lookupResult is not None {trail}
we create symbols all the way, so that can't happen

## Symbol._add_symbols#if:not declaration/return {lead}
good, just a scope creation
TODO: what if we have more than one symbol?

## Symbol._add_symbols#if:Symbol.debug_lookup~3 {post}
With partial builds we may start with a large symbol tree stripped of declarations.
Essentially any combination of noDecl, withDecl, and dupDecls seems possible.
TODO: make partial builds fully work. What should happen when the primary symbol gets
 deleted, and other duplicates exist? The full document should probably be rebuild.

## Symbol._add_symbols.makeCandSymbol {lead}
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

## Symbol._add_symbols#if:len(withDecl) == 0/else/for:symbol in withDecl/if:symbol.declaration.objectType != 'function' {lead}
but all existing must be functions as well,
otherwise we declare it to be a duplicate

## Symbol._add_symbols#if:len(withDecl) == 0/else/for:symbol in withDecl/if:symbol.declaration.objectType != 'function'/call:handleDuplicateDeclaration/arg:symbol {post}
(not reachable)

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

## Symbol.merge_with.unconditionalAdd#call:self._children.append {lead}
TODO: hmm, should we prune by docnames?

## Symbol.merge_with#for:otherChild in other._children/if:otherChild.declaration is None/else/for:symbol in symbols/if:symbol.declaration is None/assign:ourChild {lead}
if in the end we have non-matching, but have an empty one,
then just continue with that

## Symbol.merge_with#for:otherChild in other._children/if:otherChild.declaration and otherChild.docname in docnames/if:not ourChild.declaration/else/if:otherChild.declaration.objectType == ourChild.declaration.objectType and otherChild.declaration.objectType in ('templateParam', 'functionParam') and ourChild.parent.declaration == otherChild.parent.declaration/pass {lead}
`ourChild` was just created during merging by the call
to `_fill_empty` on the parent and can be ignored.

## Symbol.merge_with#for:otherChild in other._children/if:otherChild.declaration and otherChild.docname in docnames/if:not ourChild.declaration/else/if:otherChild.declaration.objectType == ourChild.declaration.objectType and otherChild.declaration.objectType in ('templateParam', 'functionParam') and ourChild.parent.declaration == otherChild.parent.declaration/else/assign:msg~1 {lead}
Both have declarations, and in the same docname.
This can apparently happen, it should be safe to
just ignore it, right?
Hmm, only on duplicate declarations, right?

## Symbol.find_name#if:Symbol.debug_lookup~1 {lead}
templateShorthand: missing template parameter lists for templates is ok
If the first component is None,
then the second component _may_ be a string explaining why.

## Symbol.find_name.onMissingQualifiedSymbol#if:parentSymbol.declaration is not None {lead}
TODO: Maybe search without template args?
      Though, the correctPrimaryTemplateArgs does
      that for primary templates.
      Is there another case where it would be good?

## Symbol.find_name#if:lookupResult is None/if:Symbol.debug_lookup {lead}
if it was a part of the qualification that could not be found

## Symbol.find_name#assign:symbol {lead}
try without template params and args

## Symbol.find_declaration#if:Symbol.debug_lookup~1 {lead}
templateShorthand: missing template parameter lists for templates is ok

## DefinitionParser._parse_literal#param:self {post}
-> integer-literal
 | character-literal
 | floating-literal
 | string-literal
 | boolean-literal -> "false" | "true"
 | pointer-literal -> "nullptr"
 | user-defined-literal

## DefinitionParser._parse_literal._udl#assign:ident {lead}
hmm, should we care if it's a keyword?
it looks like GCC does not disallow keywords

## DefinitionParser._parse_literal#if:self.match(char_literal_re) {lead}
character-literal

## DefinitionParser._parse_literal#if:self.match(char_literal_re)/assign:prefix/arg:1 {trail}
may be None when no prefix

## DefinitionParser._parse_fold_or_paren_expression#if:self.current_char != '(' {lead}
"(" expression ")"
fold-expression
-> ( cast-expression fold-operator ... )
 | ( ... fold-operator cast-expression )
 | ( cast-expression fold-operator ... fold-operator cast-expression

## DefinitionParser._parse_fold_or_paren_expression#if:self.skip_string_and_ws("...")/if:not self.match(_fold_operator_re) {lead}
( ... fold-operator cast-expression )

## DefinitionParser._parse_fold_or_paren_expression#assign:pos {lead}
try first parsing a unary right fold, or a binary fold

## DefinitionParser._parse_fold_or_paren_expression#try/except:DefinitionError/try {lead}
fall back to a paren expression

## DefinitionParser._parse_fold_or_paren_expression#if:self.skip_string(')') {lead}
now it definitely is a fold expression

## DefinitionParser._parse_primary_expression#call:self.skip_ws~1 {lead}
literal
"this"
lambda-expression
"(" expression ")"
fold-expression
id-expression -> we parse this with _parse_nested_name

## DefinitionParser._parse_primary_expression#assign:res~2 {lead}
TODO: try lambda expression

## DefinitionParser._parse_initializer_list#call:self.skip_ws {lead}
Parse open and close with the actual initializer-list in between
-> initializer-clause '...'[opt]
 | initializer-list ',' initializer-clause '...'[opt]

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
 | postfix "." "template" [opt] id-expression
 | postfix "->" "template" [opt] id-expression
 | postfix "." pseudo-destructor-name
 | postfix "->" pseudo-destructor-name
 | postfix "++"
 | postfix "--"
 | simple-type-specifier "(" expression-list [opt] ")"
 | simple-type-specifier braced-init-list
 | typename-specifier "(" expression-list [opt] ")"
 | typename-specifier braced-init-list
 | "dynamic_cast" "<" type-id ">" "(" expression ")"
 | "static_cast" "<" type-id ">" "(" expression ")"
 | "reinterpret_cast" "<" type-id ">" "(" expression ")"
 | "const_cast" "<" type-id ">" "(" expression ")"
 | "typeid" "(" expression ")"
 | "typeid" "(" type-id ")"

## DefinitionParser._parse_postfix_expression#if:cast is not None/else {trail}
a primary expression or a type

## DefinitionParser._parse_postfix_expression#if:cast is not None/else/try/except:DefinitionError/try/assign:prefix {lead}
we are potentially casting, so save parens for us
TODO: hmm, would we need to try both with operatorCast and with None?

## DefinitionParser._parse_postfix_expression#if:cast is not None/else/try/except:DefinitionError/try/call:self.skip_ws {lead}
 | simple-type-specifier "(" expression-list [opt] ")"
 | simple-type-specifier braced-init-list
 | typename-specifier "(" expression-list [opt] ")"
 | typename-specifier braced-init-list

## DefinitionParser._parse_postfix_expression#assign:postFixes {lead}
and now parse postfixes

## DefinitionParser._parse_postfix_expression#while:True/if:prefixType in ('expr', 'cast', 'typeid')/if:self.skip_string('.')/if:self.skip_string('*')/assign:self.pos {lead}
don't steal the dot

## DefinitionParser._parse_postfix_expression#while:True/if:prefixType in ('expr', 'cast', 'typeid')/if:self.skip_string('.')/if:self.skip_string('*')/elif:self.skip_string('..')/assign:self.pos {lead}
don't steal the dot

## DefinitionParser._parse_postfix_expression#while:True/if:prefixType in ('expr', 'cast', 'typeid')/if:self.skip_string('->')/if:self.skip_string('*')/assign:self.pos {lead}
don't steal the arrow

## DefinitionParser._parse_unary_expression#call:self.skip_ws~1 {lead}
-> postfix
 | "++" cast
 | "--" cast
 | unary-operator cast -> (* | & | + | - | ! | ~) cast
The rest:
 | "sizeof" unary
 | "sizeof" "(" type-id ")"
 | "sizeof" "..." "(" identifier ")"
 | "alignof" "(" type-id ")"
 | noexcept-expression -> noexcept "(" expression ")"
 | new-expression
 | delete-expression

## DefinitionParser._parse_unary_expression#for:op in _expression_unary_ops/if:op[0] in 'cn' {lead}
TODO: hmm, should we be able to backtrack here?

## DefinitionParser._parse_unary_expression#assign:pos~1 {lead}
new-expression

## DefinitionParser._parse_unary_expression#if:not self.skip_word_and_ws('new')/else/assign:isNewTypeId {lead}
new-placement[opt] new-type-id new-initializer[opt]
new-placement[opt] ( type-id ) new-initializer[opt]

## DefinitionParser._parse_unary_expression#if:not self.skip_word_and_ws('new')/else/if:self.skip_string_and_ws('(')/call:self.fail {lead}
either this is a new-placement or it's the second production
without placement, and it's actually the ( type-id ) part

## DefinitionParser._parse_unary_expression#if:not self.skip_word_and_ws('new')/else/if:self.skip_string_and_ws('(')/call:self.fail/arg:"Sorry, neither new-placement nor parenthesised type-id " "in new-epression is supported yet." {post}
set isNewTypeId = False if it's (type-id)

## DefinitionParser._parse_unary_expression#assign:pos~2 {lead}
delete-expression

## DefinitionParser._parse_cast_expression#assign:pos {lead}
-> unary  | "(" type-id ")" cast

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr {lead}
logical-or     = logical-and      ||
logical-and    = inclusive-or     &&
inclusive-or   = exclusive-or     |
exclusive-or   = and              ^
and            = equality         &
equality       = relational       ==, !=
relational     = shift            <, >, <=, >=, <=>
shift          = additive         <<, >>
additive       = multiplicative   +, -
multiplicative = pm               *, /, %
pm             = cast             .*, ->*

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr#while:True/for:op in _expression_bin_ops[opId]/if:op == '&' and self.current_char == '&'/assign:self.pos {lead}
don't split the && 'token'

## DefinitionParser._parse_logical_or_expression._parse_bin_op_expr#while:True/for:op in _expression_bin_ops[opId]/if:op == '&' and self.current_char == '&'/break {lead}
and btw. && has lower precedence, so we are done

## DefinitionParser._parse_conditional_expression_tail#param:inTemplate {post}
Consumes the orExprHead on success.

## DefinitionParser._parse_conditional_expression_tail#call:self.skip_ws~1 {lead}
-> "?" expression ":" assignment-expression

## DefinitionParser._parse_assignment_expression#param:self {post}
-> conditional-expression
 | logical-or-expression assignment-operator initializer-clause
 | yield-expression -> "co_yield" assignment-expression
                     | "co_yield" braced-init-list
 | throw-expression -> "throw" assignment-expression[opt]
TODO: yield-expression
TODO: throw-expression

## DefinitionParser._parse_assignment_expression#assign:leftExpr {lead}
Now we have (after expanding conditional-expression:
    logical-or-expression
  | logical-or-expression "?" expression ":" assignment-expression
  | logical-or-expression assignment-operator initializer-clause

## DefinitionParser._parse_assignment_expression#assign:condExpr {lead}
the ternary operator

## DefinitionParser._parse_assignment_expression#for:op in _expression_assignment_ops {lead}
and actual assignment

## DefinitionParser._parse_assignment_expression#return {lead}
just a logical-or-expression

## DefinitionParser._parse_constant_expression#assign:orExpr {lead}
-> conditional-expression ->
   logical-or-expression
 | logical-or-expression "?" expression ":" assignment-expression

## DefinitionParser._parse_expression#assign:exprs {lead}
-> assignment-expression
 | expression "," assignment-expression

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

## DefinitionParser._parse_operator {lead}
==========================================================================

## DefinitionParser._parse_operator#if:self.match(_operator_re) {lead}
adapted from the old code
yay, a regular operator definition

## DefinitionParser._parse_operator#for:op in 'new', 'delete' {lead}
new/delete operator?

## DefinitionParser._parse_operator#if:self.skip_string('""') {lead}
user-defined literal?

## DefinitionParser._parse_operator#assign:type {lead}
oh well, looks like a cast operator definition.
In that case, eat another type.

## DefinitionParser._parse_template_argument_list#call:self.skip_ws {lead}
template-argument-list: (but we include the < and > here
   template-argument ...[opt]
   template-argument-list, template-argument ...[opt]
template-argument:
   constant-expression
   type-id
   id-expression

## DefinitionParser._parse_nested_name#while:1/if:self.skip_word_and_ws('operator')/else/if:identifier in _keywords {lead}
make sure there isn't a keyword

## DefinitionParser._parse_nested_name#while:1/assign:pos {lead}
try greedily to get template arguments,
but otherwise a < might be because we are in an expression

## DefinitionParser._parse_simple_type_specifiers {lead}
==========================================================================

## DefinitionParser._parse_simple_type_specifiers#assign:names {trail}
the parsed sequence

## DefinitionParser._parse_trailing_type_spec#call:self.skip_ws~1 {lead}
fundamental types, https://en.cppreference.com/w/cpp/language/type
and extensions

## DefinitionParser._parse_trailing_type_spec#call:self.skip_ws~2 {lead}
decltype

## DefinitionParser._parse_trailing_type_spec#assign:prefix {lead}
prefixed

## DefinitionParser._parse_parameters_and_qualifiers#if:not self.skip_string(')')/while:1/assign:arg {lead}
note: it seems that function arguments can always be named,
even in function pointers and similar.

## DefinitionParser._parse_parameters_and_qualifiers#if:not self.skip_string(')')/while:1/call:args.append {lead}
TODO: parse default parameters # TODO: didn't we just do that?

## DefinitionParser._parse_parameters_and_qualifiers#if:not const {trail}
the can be permuted

## DefinitionParser._parse_parameters_and_qualifiers#if:not override/assign:override/arg:'override' {trail}
they can be permuted

## DefinitionParser._parse_parameters_and_qualifiers#if:paramMode == 'function' and self.skip_string('=') {lead}
if this is a function pointer we should not swallow an initializer

## DefinitionParser._parse_decl_specs_simple {doc}
Just parse the simple ones.

## DefinitionParser._parse_decl_specs_simple#while:1 {trail}
accept any permutation of a subset of some decl-specs

## DefinitionParser._parse_declarator_name_suffix#if:named == 'maybe' {lead}
now we should parse the name, and then suffixes

## DefinitionParser._parse_declarator_name_suffix#if:named == 'maybe'/elif:named == 'single'/if:self.match(identifier_re)/call:self.skip_ws {lead}
if it's a member pointer, we may have '::', which should be an error

## DefinitionParser._parse_declarator_name_suffix#if:paramQual is None and len(arrayOps) == 0/if:named and paramMode == 'type' and typed {lead}
perhaps a bit-field

## DefinitionParser._parse_declarator#if:paramMode not in ('type', 'function', 'operatorCast', 'new') {lead}
'typed' here means 'parse return type stuff'

## DefinitionParser._parse_declarator#if:typed and self.skip_string("&") {lead}
TODO: shouldn't we parse an R-value ref here first?

## DefinitionParser._parse_declarator#if:typed and self.current_char == '(' {trail}
note: peeking, not skipping

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/if:paramMode == "operatorCast"/return {lead}
TODO: we should be able to parse cast operators which return
function pointers. For now, just hax it and ignore.

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/assign:pos {lead}
maybe this is the beginning of params and quals,try that first,
otherwise assume it's noptr->declarator > ( ptr-declarator )

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/try/assign:res {lead}
assume this is params and quals

## DefinitionParser._parse_declarator#if:typed and self.current_char == '('/try/except:DefinitionError/try/assign:inner {lead}
TODO: hmm, if there is a name, it must be in inner, right?
TODO: hmm, if there must be parameters, they must be
      inside, right?

## DefinitionParser._parse_declarator#if:typed {trail}
pointer to member

## DefinitionParser._parse_declarator#try/if:self.current_char == '<' {lead}
this is a heuristic for error messages, for when there is a < after a
nested name, but it was not a successful template argument list

## DefinitionParser._parse_initializer#call:self.skip_ws {lead}
initializer                           # global vars
-> brace-or-equal-initializer
 | '(' expression-list ')'

brace-or-equal-initializer            # member vars
-> '=' initializer-clause
 | braced-init-list

initializer-clause  # function params, non-type template params (with '=' in front)
-> assignment-expression
 | braced-init-list

we don't distinguish between global and member vars, so disallow paren:

-> braced-init-list             # var only
 | '=' assignment-expression
 | '=' braced-init-list

## DefinitionParser._parse_initializer#if:outer == 'member'~2/elif:outer is None {trail}
function parameter

## DefinitionParser._parse_type {doc}

        named=False|'maybe'|True: 'maybe' is e.g., for function objects which
        doesn't need to name the arguments

        outer == operatorCast: annoying case, we should not take the params
        

## DefinitionParser._parse_type#if:outer {trail}
always named

## DefinitionParser._parse_type#if:outer in ('type', 'function')/assign:prevErrors {lead}
We allow type objects to just be a name.
Some functions don't have normal return types: constructors,
destructors, cast operators

## DefinitionParser._parse_type#if:outer in ('type', 'function')/try {lead}
first try without the type

## DefinitionParser._parse_type#if:outer in ('type', 'function')/try/if:outer == 'function'/call:self.skip_ws {lead}
Allow trailing requires on functions.

## DefinitionParser._parse_type#if:outer in ('type', 'function')/try/except:DefinitionError/try/except:DefinitionError/if:True {lead}
Retain the else branch for easier debugging.
TODO: it would be nice to save the previous stacktrace
      and output it here.

## DefinitionParser._parse_type#if:outer in ('type', 'function')/try/except:DefinitionError/try/except:DefinitionError/if:True/else/assign:self.pos {lead}
For testing purposes.
do it again to get the proper traceback (how do you
reliably save a traceback when an exception is
constructed?)

## DefinitionParser._parse_type_with_init#assign:pos {lead}
it could also be a constrained type parameter, e.g., C T = int&

## DefinitionParser._parse_type_with_init#try~1/if:init is None {lead}
note: init may be None if there is no =

## DefinitionParser._parse_type_with_init#try~1/call:self.skip_ws {lead}
we parsed an expression, so we must have a , or a >,
otherwise the expression didn't get everything

## DefinitionParser._parse_type_with_init#try~1/if:self.current_char != ',' and self.current_char != '>'/assign:self.pos {lead}
pretend it didn't happen

## DefinitionParser._parse_type_with_init#try~1/if:self.current_char != ',' and self.current_char != '>'/else/return {lead}
we assume that it was indeed an expression

## DefinitionParser._parse_enum#assign:scoped {trail}
is set by CPPEnumObject

## DefinitionParser._parse_template_parameter {lead}
==========================================================================

## DefinitionParser._parse_template_parameter#if:self.skip_word('template')/assign:nestedParams {lead}
declare a template template parameter

## DefinitionParser._parse_template_parameter#try/assign:key {lead}
Unconstrained type parameter or template type parameter

## DefinitionParser._parse_template_parameter#try/except:DefinitionError/try/assign:self.pos {lead}
non-type parameter or constrained type parameter

## DefinitionParser._parse_template_parameter_list#assign:templateParams {lead}
only: '<' parameter-list '>'
we assume that 'template' has just been parsed

## DefinitionParser._parse_template_introduction#assign:params {lead}
for sure it must be a template introduction now

## DefinitionParser._parse_template_introduction#while:1/if:txt_identifier in _keywords {lead}
make sure there isn't a keyword

## DefinitionParser._parse_requires_clause#call:self.skip_ws {lead}
requires-clause -> 'requires' constraint-logical-or-expression
constraint-logical-or-expression
  -> constraint-logical-and-expression
   | constraint-logical-or-expression '||' constraint-logical-and-expression
constraint-logical-and-expression
  -> primary-expression
   | constraint-logical-and-expression '&&' primary-expression

## DefinitionParser._parse_template_declaration_prefix#while:1/assign:params {lead}
the saved position is only used to provide a better error message

## DefinitionParser.parse_xref_object#try/call:self.skip_ws {lead}
if there are '()' left, just skip them

## DefinitionParser.parse_xref_object#try/except:DefinitionError/try/call:self.skip_ws {lead}
if there are '()' left, just skip them

## CPPObject {doc}
Description of a C++ language object.

## CPPObject._add_enumerator_to_parent#assign:symbol {lead}
find the parent, if it exists && is an enum
                    && it's unscoped,
                 then add the name to the parent scope

## CPPObject._add_enumerator_to_parent#if:parentSymbol.parent is None/return {lead}
TODO: we could warn, but it is somewhat equivalent to unscoped
enums, without the enum

## CPPObject._add_enumerator_to_parent#if:parentSymbol.parent is None/return {trail}
no parent

## CPPObject._add_enumerator_to_parent#if:parentDecl is None/return {lead}
the parent is not explicitly declared
TODO: we could warn, but it could be a style to just assume
enumerator parents to be scoped

## CPPObject._add_enumerator_to_parent#if:parentDecl.objectType != 'enum'/return {lead}
TODO: maybe issue a warning, enumerators in non-enums is weird,
but it is somewhat equivalent to unscoped enums, without the enum

## CPPObject._add_enumerator_to_parent#if:s is not None/return {lead}
something is already declared with that name

## CPPObject.add_target_and_index#assign:ids~1 {lead}
general note: name must be lstrip(':')'ed, to remove "::"

## CPPObject.add_target_and_index#assign:ids~2 {lead}
let's keep the newest first

## CPPObject.add_target_and_index#assert:newestId {trail}
shouldn't be None

## CPPObject.add_target_and_index#assign:isInConcept {lead}
Add index entry, but not if it's a declaration inside a concept

## CPPObject.add_target_and_index#if:newestId not in self.state.document.ids/assign:names {lead}
if the name is not unique, the first one will win

## CPPObject.add_target_and_index#if:newestId not in self.state.document.ids/assert:newestId {lead}
always add the newest id

## CPPObject.add_target_and_index#if:newestId not in self.state.document.ids/for:id in ids[1:] {lead}
only add compatibility ids when there are no conflicts

## CPPObject.add_target_and_index#if:newestId not in self.state.document.ids/for:id in ids[1:]/if:not id {trail}
is None when the element didn't exist in that version

## CPPObject.run#assign:env {trail}
from ObjectDescription.run

## CPPObject.run#assign:parentSymbol {lead}
The lookup keys assume that no nested scopes exists inside overloaded functions.
(see also #5191)
Example:
.. cpp:function:: void f(int)
.. cpp:function:: void f(double)

   .. cpp:function:: void g()

      :cpp:any:`boom`

So we disallow any signatures inside functions.

## CPPObject.run#assign:env.temp_data['cpp:last_symbol'] {lead}
When multiple declarations are made in the same directive
they need to know about each other to provide symbol lookup for function parameters.
We use last_symbol to store the latest added declaration in a directive.

## CPPObject.handle_signature#try~1/except:DefinitionError/assign:name {lead}
It is easier to assume some phony name than handling the error in
the possibly inner declarations.

## CPPObject.handle_signature#try~2/assert:symbol.siblingAbove is None {lead}
append the new declaration to the sibling list

## CPPObject.handle_signature#try~2/except:_DuplicateSymbolError/assign:self.env.temp_data['cpp:last_symbol'] {lead}
Assume we are actually in the old symbol,
instead of the newly created duplicate.

## CPPObject.handle_signature#assign:options {lead}
note: handle_signature may be called multiple time per directive,
if it has multiple signatures, so don't mess with the original options.

## CPPClassObject.display_object_type#assert:self.objtype in ('class', 'struct') {lead}
the distinction between class and struct is only cosmetic

## CPPNamespaceObject {doc}

    This directive is just to tell Sphinx that we're documenting stuff in
    namespace foo.
    

## AliasTransform._render_symbol#if:recurse/if:skipThis/else/assign:desc['objtype'] {lead}
'desctype' is a backwards compatible attribute

## AliasTransform.apply#for:node in self.document.findall(AliasNode)/if:ast is None/assign:signode~1 {lead}
could not be parsed, so stop here

## AliasTransform.apply#for:node in self.document.findall(AliasNode)/assert:parentSymbol {trail}
should be there

## CPPAliasObject.run {doc}

        On purpose this doesn't call the ObjectDescription version, but is based on it.
        Each alias signature may expand into multiple real signatures (an overload set).
        The code is therefore based on the ObjectDescription version.
        

## CPPAliasObject.run#assign:node['objtype'] {lead}
'desctype' is a backwards compatible attribute

## CPPXRefRole.process_link#if:not has_explicit_title~1/assign:title {lead}
major hax: replace anon names via simple string manipulation.
Can this actually fail?

## CPPXRefRole.process_link#if:refnode['reftype'] == 'any'/if:not has_explicit_title and title.endswith('()') {lead}
Assume the removal part of fix_parens for :any: refs.
The addition part is done with the reference is resolved.

## CPPXRefRole.process_link#if:not has_explicit_title~2 {lead}
TODO: should this really be here?

## CPPXRefRole.process_link#if:not has_explicit_title~2/assign:target/arg:'~' {trail}
only has a meaning for the title

## CPPXRefRole.process_link#if:not has_explicit_title~2/if:title[:1] == '~' {lead}
if the first character is a tilde, don't display the module/class
parts of the contents

## CPPExprRole.class_type {lead}
render the expression as inline code

## CPPExprRole.__init__#if:asCode/else/assign:self.class_type {lead}
render the expression as inline text

## CPPExprRole.run#try {lead}
attempt to mimic XRefRole classes, except that...

## CPPExprRole.run#try/except:DefinitionError/return {lead}
see below

## CPPExprRole.run#assign:signode {lead}
...most if not all of these classes should really apply to the individual references,
not the container node

## CPPDomain {doc}
C++ language domain.

    There are two 'object type' attributes being used::

    - Each object created from directives gets an assigned .objtype from ObjectDescription.run.
      This is simply the directive name.
    - Each declaration (see the distinction in the directives dict below) has a nested .ast of
      type ASTDeclaration. That object has .objectType which corresponds to the keys in the
      object_types dict below. They are the core different types of declarations in C++ that
      one can document.
    

## CPPDomain.object_types#key:functionParam {lead}
generated object types

## CPPDomain.directives#key:class {lead}
declarations

## CPPDomain.directives#key:namespace {lead}
scope control

## CPPDomain.directives#key:alias {lead}
other

## CPPDomain.initial_data#key:names {trail}
full name for indexing -> docname

## CPPDomain.merge_domaindata#for:name, docname in otherdata['names'].items()/if:docname in docnames/if:name not in ourNames {post}
no need to warn on duplicates, the symbol merge already does that

## CPPDomain._resolve_xref_inner#if:typ in ('any', 'func') {lead}
add parens again for those that could be functions

## CPPDomain._resolve_xref_inner.findWarning {lead}
as arg to stop flake8 from complaining

## CPPDomain._resolve_xref_inner.findWarning#assign:parser2 {lead}
hax on top of the paren hax to try to get correct errors

## CPPDomain._resolve_xref_inner.findWarning#return {lead}
strange, that we don't get the error now, use the original

## CPPDomain._resolve_xref_inner#if:parentKey/assert:parentSymbol {trail}
should be there

## CPPDomain._resolve_xref_inner#if:isShorthand~1/assign:searchInSiblings {lead}
let's be conservative with the sibling lookup for now

## CPPDomain._resolve_xref_inner#if:isShorthand~1/if:symbols is None/if:typ == 'identifier'/if:failReason == 'templateParamInQualified'/raise:NoUri {lead}
this is an xref we created as part of a signature,
so don't warn for names nested in template parameters

## CPPDomain._resolve_xref_inner#if:isShorthand~1/if:symbols is None/else/assign:s {lead}
just refer to the arbitrarily first symbol

## CPPDomain._resolve_xref_inner#if:typ != "identifier" {lead}
the non-identifier refs are cross-references, which should be processed:
- fix parenthesis due to operator() and add_function_parentheses

## CPPDomain._resolve_xref_inner#if:typ != "identifier"/assign:addParen {lead}
If it's operator(), we need to add '()' if explicit function parens
are requested. Then the Sphinx machinery will add another pair.
Also, if it's an 'any' ref that resolves to a function, we need to add
parens as well.
However, if it's a non-shorthand function ref, for a function that
takes no arguments, then we may need to add parens again as well.

## CPPDomain._resolve_xref_inner#if:typ != "identifier"/if:not node.get('refexplicit', False) and declaration.objectType == 'function'/if:isShorthand/if:env.config.add_function_parentheses and typ == 'any' {lead}
this is just the normal haxing for 'any' roles

## CPPDomain._resolve_xref_inner#if:typ != "identifier"/if:not node.get('refexplicit', False) and declaration.objectType == 'function'/if:isShorthand/if:env.config.add_function_parentheses and typ == 'func' and title.endswith('operator()') {lead}
and now this stuff for operator()

## CPPDomain._resolve_xref_inner#if:typ != "identifier"/if:not node.get('refexplicit', False) and declaration.objectType == 'function'/if:isShorthand/else/if:env.config.add_function_parentheses {lead}
our job here is to essentially nullify add_function_parentheses

## CPPDomain._resolve_xref_inner#if:typ != "identifier"/assign:contnode {lead}
and reconstruct the title again

## setup#call:app.add_config_value~5 {lead}
debug stuff
