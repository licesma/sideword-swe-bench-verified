---
style: plain
---

## MathematicaParser {doc}

    An instance of this class converts a string of a Wolfram Mathematica
    expression to a SymPy expression.

    The main parser acts internally in three stages:

    1. tokenizer: tokenizes the Mathematica expression and adds the missing *
        operators. Handled by ``_from_mathematica_to_tokens(...)``
    2. full form list: sort the list of strings output by the tokenizer into a
        syntax tree of nested lists and strings, equivalent to Mathematica's
        ``FullForm`` expression output. This is handled by the function
        ``_from_tokens_to_fullformlist(...)``.
    3. SymPy expression: the syntax tree expressed as full form list is visited
        and the nodes with equivalent classes in SymPy are replaced. Unknown
        syntax tree nodes are cast to SymPy ``Function`` objects. This is
        handled by ``_from_fullformlist_to_sympy(...)``.

    

## MathematicaParser.CORRESPONDENCES {lead}
left: Mathematica, right: SymPy

## MathematicaParser#for:arc, tri, h in product(('', 'Arc'), ( 'Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc'), ('', 'h')) {lead}
trigonometric, e.t.c.

## MathematicaParser#for:arc, tri, h in product(('', 'Arc'), ( 'Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc'), ('', 'h'))/if:arc {trail}
arc func

## MathematicaParser#for:arc, tri, h in product(('', 'Arc'), ( 'Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc'), ('', 'h'))/if:arc/else {trail}
non-arc func

## MathematicaParser.RULES#key:whitespace {lead}
a single whitespace to '*'

## MathematicaParser.RULES#key:add*_1 {lead}
add omitted '*' character

## MathematicaParser.RULES#key:add*_2 {lead}
add omitted '*' character (variable letter preceding)

## MathematicaParser.RULES#key:Pi {lead}
convert 'Pi' to 'pi'

## MathematicaParser.FM_PATTERN {lead}
Mathematica function name pattern

## MathematicaParser.ARG_MTRX_PATTERN {lead}
list or matrix pattern (for future usage)

## MathematicaParser.ARGS_PATTERN_TEMPLATE {lead}
regex string for function argument pattern

## MathematicaParser.TRANSLATIONS {lead}
will contain transformed CORRESPONDENCES dictionary

## MathematicaParser.cache_original {lead}
cache for a raw users' translation dictionary

## MathematicaParser.cache_compiled {lead}
cache for a compiled users' translation dictionary

## MathematicaParser._initialize_class#assign:d {lead}
get a transformed CORRESPONDENCES dictionary

## MathematicaParser.__init__#call:self.translations.update~1 {lead}
update with TRANSLATIONS (class constant)

## MathematicaParser.__init__#if:self.__class__.cache_original != additional_translations {lead}
check the latest added translations

## MathematicaParser.__init__#if:self.__class__.cache_original != additional_translations/assign:d {lead}
get a transformed additional_translations dictionary

## MathematicaParser.__init__#if:self.__class__.cache_original != additional_translations/assign:self.__class__.cache_original {lead}
update cache

## MathematicaParser.__init__#call:self.translations.update~2 {lead}
merge user's own translations

## MathematicaParser._compile_dictionary#assign:d {lead}
for return

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/call:cls._check_input~1 {lead}
check function form

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:fm~1 {lead}
uncover '*' hiding behind a whitespace

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:fm~2 {lead}
remove whitespace(s)

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:m {lead}
search Mathematica function name

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/if:m is None {lead}
if no-hit

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:fm_name {lead}
get Mathematica function name like 'Log'

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:args, end {lead}
get arguments of Mathematica function

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/if:m.start() != 0 or end != len(fm) {lead}
function side check. (e.g.) '2*Func[x]' is invalid.

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/if:args[-1][0] == '*' {lead}
check the last argument's 1st character

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:re_args {lead}
convert '*x' to '\\*x' for regex

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:xyz {lead}
for regex. Example: (?:(x|y|z))

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:patStr {lead}
string for regex compile

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:d[key] {lead}
update dictionary

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:d[key]['fs'] {trail}
SymPy function template

## MathematicaParser._compile_dictionary#for:fm, fs in dic.items()/assign:d[key]['args'] {trail}
args are ['x', 'y'] for example

## MathematicaParser._convert_function {doc}
Parse Mathematica function to SymPy one

## MathematicaParser._convert_function#assign:pat {lead}
compiled regex object

## MathematicaParser._convert_function#assign:scanned {trail}
converted string

## MathematicaParser._convert_function#assign:cur {trail}
position cursor

## MathematicaParser._convert_function#while:True/if:m is None/assign:scanned {lead}
append the rest of string

## MathematicaParser._convert_function#while:True/assign:fm {lead}
get Mathematica function name

## MathematicaParser._convert_function#while:True/assign:args, end {lead}
get arguments, and the end position of fm function

## MathematicaParser._convert_function#while:True/assign:bgn {lead}
the start position of fm function

## MathematicaParser._convert_function#while:True/assign:s~1 {lead}
convert Mathematica function to SymPy one

## MathematicaParser._convert_function#while:True/assign:cur {lead}
update cursor

## MathematicaParser._convert_function#while:True/assign:scanned {lead}
append converted part

## MathematicaParser._convert_function#while:True/assign:s~2 {lead}
shrink s

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations {lead}
no variable-length argument

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/assign:x_args {lead}
x, y,... model arguments

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/assign:d {lead}
make CORRESPONDENCES between model arguments and actual ones

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/elif:(fm, '*') in self.translations {lead}
with variable-length argument

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/elif:(fm, '*') in self.translations/assign:x_args {lead}
x, y,..*args (model arguments)

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/elif:(fm, '*') in self.translations/assign:d {lead}
make CORRESPONDENCES between model arguments and actual ones

## MathematicaParser._convert_one_function#if:(fm, len(args)) in self.translations/else {lead}
out of self.translations

## MathematicaParser._convert_one_function#assign:template {lead}
template string of converted function

## MathematicaParser._convert_one_function#assign:pat {lead}
regex pattern for x_args

## MathematicaParser._convert_one_function#while:True/assign:x {lead}
get model argument

## MathematicaParser._convert_one_function#while:True/assign:xbgn {lead}
get a start position of the model argument

## MathematicaParser._convert_one_function#while:True/assign:scanned {lead}
add the corresponding actual argument

## MathematicaParser._convert_one_function#while:True/assign:cur {lead}
update cursor to the end of the model argument

## MathematicaParser._convert_one_function#while:True/assign:template {lead}
shrink template

## MathematicaParser._convert_one_function#assign:s {lead}
update to swapped string

## MathematicaParser._get_args {doc}
Get arguments of a Mathematica function

## MathematicaParser._get_args#assign:s {trail}
whole string

## MathematicaParser._get_args#assign:anc {trail}
pointing the first letter of arguments

## MathematicaParser._get_args#assign:square, curly/item:[]~1 {trail}
stack for brakets

## MathematicaParser._get_args#assign:cur {lead}
current cursor

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == ',' and (not square) and (not curly) {lead}
extract one argument

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == ',' and (not square) and (not curly)/call:args.append/arg:s[cur:i] {trail}
add an argument

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == ',' and (not square) and (not curly)/assign:cur {trail}
move cursor

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == '{' {lead}
handle list or matrix (for future usage)

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == '[' {lead}
seek corresponding ']' with skipping irrevant ones

## MathematicaParser._get_args#for:i, c in enumerate(s[anc:], anc)/if:c == '['/elif:c == ']'/if:square/else {trail}
empty stack

## MathematicaParser._get_args#assign:func_end {lead}
the next position to ']' bracket (the function end)

## MathematicaParser._parse_old#call:self._check_input {lead}
input check

## MathematicaParser._parse_old#assign:s~1 {lead}
uncover '*' hiding behind a whitespace

## MathematicaParser._parse_old#assign:s~2 {lead}
remove whitespace(s)

## MathematicaParser._parse_old#assign:s~3 {lead}
add omitted '*' character

## MathematicaParser._parse_old#assign:s~5 {lead}
translate function

## MathematicaParser._parse_old#assign:s~6 {lead}
'^' to '**'

## MathematicaParser._parse_old#assign:s~7 {lead}
'Pi' to 'pi'

## MathematicaParser._parse_old#return {lead~1}
'{', '}' to '[', ']', respectively

## MathematicaParser._parse_old#return {lead~2}
       s = cls._replace(s, '{')   # currently list is not taken into account
       s = cls._replace(s, '}')

## MathematicaParser._get_tokenizer#if:self._regex_tokenizer is not None/return {lead}
Check if the regular expression has already been compiled:

## MathematicaParser._from_mathematica_to_tokens#assign:code_splits {lead}
Find strings:

## MathematicaParser._from_mathematica_to_tokens#for:i, code_split in enumerate(code_splits) {lead}
Remove comments:

## MathematicaParser._from_mathematica_to_tokens#assign:token_lists {lead}
Tokenize the input strings with a regular expression:

## MathematicaParser._from_mathematica_to_tokens#while:tokens and tokens[0] == "\n" {lead}
Remove newlines at the beginning

## MathematicaParser._from_mathematica_to_tokens#while:tokens and tokens[-1] == "\n" {lead}
Remove newlines at the end

## MathematicaParser._from_tokens_to_fullformlist#while:pointer < len(tokens)/if:token in self._enclosure_open/elif:token in self._enclosure_close/if:self._enclosure_open[ind] != open_seq[-1]/if:token == "]]" and open_seq[-1] == "["/if:open_seq[-2] == "["/call:tokens.insert {lead}
These two lines would be logically correct, but are
unnecessary:
token = "]"
tokens[pointer] = "]"

## MathematicaParser._util_remove_newlines#while:pointer < size/if:token == "\n"/if:inside_enclosure/call:tokens.pop {lead}
Ignore newlines inside enclosures

## MathematicaParser._util_add_missing_asterisks#while:pointer < size/if:pointer > 0 and self._is_valid_star1(tokens[pointer - 1]) and self._is_valid_star2(tokens[pointer])/if:tokens[pointer] == "(" {lead}
This is a trick to add missing * operators in the expression,
`"*" in op_dict` makes sure the precedence level is the same as "*",
while `not self._is_op( ... )` makes sure this and the previous
expression are not operators.

## MathematicaParser._util_add_missing_asterisks#while:pointer < size/if:pointer > 0 and self._is_valid_star1(tokens[pointer - 1]) and self._is_valid_star2(tokens[pointer])/if:tokens[pointer] == "("/assign:tokens[pointer] {lead}
( has already been processed by now, replace:

## MathematicaParser._parse_after_braces#for:op_type, grouping_strat, op_dict in reversed(self._mathematica_op_precedence)/while:pointer < size/if:isinstance(token, str) and token in op_dict/if:token in ("+", "-") and op_type == self.PREFIX and pointer > 0 and not self._is_op(tokens[pointer - 1])/assign:pointer {lead}
Make sure that PREFIX + - don't match expressions like a + b or a - b,
the INFIX + - are supposed to match that expression:

## MathematicaParser._parse_after_braces#if:len(tokens) > 1 or (len(lines) == 0 and len(tokens) == 0)/if:changed/return {lead}
Trick to deal with cases in which an operator with lower
precedence should be transformed before an operator of higher
precedence. Such as in the case of `#&[x]` (that is
equivalent to `Lambda(d_, d_)(x)` in SymPy). In this case the
operator `&` has lower precedence than `[`, but needs to be
evaluated first because otherwise `# (&[x])` is not a valid
expression:

## MathematicaParser._from_fullform_to_fullformlist {doc}

        Parses FullForm[Downvalues[]] generated by Mathematica
        

## MathematicaParser._node_conversions#arg:TrigExpand {lead}
Gamma=gamma,

## MathematicaParser._node_conversions#arg:Null {lead}
Sum=Sum_doit,
Module=With,
Block=With,
