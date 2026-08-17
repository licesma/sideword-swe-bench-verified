---
style: plain
---

## mathematica {doc}
Users can add their own translation dictionary
    # Example
    In [1]: mathematica('Log3[9]', {'Log3[x]':'log(x,3)'})
    Out[1]: 2
    In [2]: mathematica('F[7,5,3]', {'F[*x]':'Max(*x)*Min(*x)'})
    Out[2]: 21
    variable-length argument needs '*' character 

## MathematicaParser {doc}
An instance of this class converts a string of a basic Mathematica
    expression to SymPy style. Output is string type.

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

## MathematicaParser.parse#call:self._check_input {lead}
input check

## MathematicaParser.parse#assign:s~1 {lead}
uncover '*' hiding behind a whitespace

## MathematicaParser.parse#assign:s~2 {lead}
remove whitespace(s)

## MathematicaParser.parse#assign:s~3 {lead}
add omitted '*' character

## MathematicaParser.parse#assign:s~5 {lead}
translate function

## MathematicaParser.parse#assign:s~6 {lead}
'^' to '**'

## MathematicaParser.parse#assign:s~7 {lead}
'Pi' to 'pi'

## MathematicaParser.parse#return {lead~1}
'{', '}' to '[', ']', respectively

## MathematicaParser.parse#return {lead~2}
       s = cls._replace(s, '{')   # currently list is not taken into account
       s = cls._replace(s, '}')
