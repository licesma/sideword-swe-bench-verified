---
style: plain
---

## BaseParser {doc}
Base Class for the C parser

## BaseParser.__init__ {doc}
Initializes the Base parser creating a Clang AST index

## BaseParser.diagnostics {doc}
Diagostics function for the Clang AST

## CCodeConverter~1 {doc}
The Code Convereter for Clang AST

        The converter object takes the C source code or file as input and
        converts them to SymPy Expressions.
        

## CCodeConverter.__init__~1 {doc}
Initializes the code converter

## CCodeConverter.parse {doc}
Function to parse a file with C source code

            It takes the filename as an attribute and creates a Clang AST
            Translation Unit parsing the file.
            Then the transformation function is called on the transaltion unit,
            whose reults are collected into a list which is returned by the
            function.

            Parameters
            ==========

            filenames : string
                Path to the C file to be parsed

            flags: list
                Arguments to be passed to Clang while parsing the C code

            Returns
            =======

            py_nodes: list
                A list of SymPy AST nodes

            

## CCodeConverter.parse_str {doc}
Function to parse a string with C source code

            It takes the source code as an attribute, stores it in a temporary
            file and creates a Clang AST Translation Unit parsing the file.
            Then the transformation function is called on the transaltion unit,
            whose reults are collected into a list which is returned by the
            function.

            Parameters
            ==========

            source : string
                Path to the C file to be parsed

            flags: list
                Arguments to be passed to Clang while parsing the C code

            Returns
            =======

            py_nodes: list
                A list of SymPy AST nodes

            

## CCodeConverter.transform {doc}
Transformation Function for Clang AST nodes

            It determines the kind of node and calls the respective
            transformation function for that node.

            Raises
            ======

            NotImplementedError : if the transformation for the provided node
            is not implemented

            

## CCodeConverter.transform_var_decl {doc}
Transformation Function for Variable Declaration

            Used to create nodes for variable declarations and assignments with
            values or function call for the respective nodes in the clang AST

            Returns
            =======

            A variable node as Declaration, with the initial value if given

            Raises
            ======

            NotImplementedError : if called for data types not currently
            implemented

            Notes
            =====

            The function currently supports following data types:

            Boolean:
                bool, _Bool

            Integer:
                8-bit: signed char and unsigned char
                16-bit: short, short int, signed short,
                    signed short int, unsigned short, unsigned short int
                32-bit: int, signed int, unsigned int
                64-bit: long, long int, signed long,
                    signed long int, unsigned long, unsigned long int

            Floating point:
                Single Precision: float
                Double Precision: double
                Extended Precision: long double

            

## CCodeConverter.transform_var_decl#try/while:child.kind == cin.CursorKind.NAMESPACE_REF {lead}
ignoring namespace and type details for the variable

## CCodeConverter.transform_function_decl {doc}
Transformation Function For Function Declaration

            Used to create nodes for function declarations and definitions for
            the respective nodes in the clang AST

            Returns
            =======

            function : Codegen AST node
                - FunctionPrototype node if function body is not present
                - FunctionDefinition node if the function body is present


            

## CCodeConverter.transform_function_decl#try/while:child.kind == cin.CursorKind.NAMESPACE_REF {lead}
If the node has any children, the first children will be the
return type and namespace for the function declaration. These
nodes can be ignored.

## CCodeConverter.transform_function_decl#try/try {lead}
Subsequent nodes will be the parameters for the function.

## CCodeConverter.transform_parm_decl {doc}
Transformation function for Parameter Declaration

            Used to create parameter nodes for the required functions for the
            respective nodes in the clang AST

            Returns
            =======

            param : Codegen AST Node
                Variable node with the value nad type of the variable

            Raises
            ======

            ValueError if multiple children encountered in the parameter node

            

## CCodeConverter.transform_parm_decl#try~1/while:child.kind in [cin.CursorKind.NAMESPACE_REF, cin.CursorKind.TYPE_REF, cin.CursorKind.TEMPLATE_REF] {lead}
Any namespace nodes can be ignored

## CCodeConverter.transform_parm_decl#try~1/assign:lit {lead}
If there is a child, it is the default value of the parameter.

## CCodeConverter.transform_integer_literal {doc}
Transformation function for integer literal

            Used to get the value and type of the given integer literal.

            Returns
            =======

            val : list
                List with two arguments type and Value
                type contains the type of the integer
                value contains the value stored in the variable

            Notes
            =====

            Only Base Integer type supported for now

            

## CCodeConverter.transform_integer_literal#try/except:StopIteration/assign:value {lead}
No tokens

## CCodeConverter.transform_floating_literal {doc}
Transformation function for floating literal

            Used to get the value and type of the given floating literal.

            Returns
            =======

            val : list
                List with two arguments type and Value
                type contains the type of float
                value contains the value stored in the variable

            Notes
            =====

            Only Base Float type supported for now

            

## CCodeConverter.transform_floating_literal#try/except:(StopIteration, ValueError)/assign:value {lead}
No tokens

## CCodeConverter.transform_string_literal#pass {lead~1}
TODO: No string type in AST
type =
try:
   value = next(node.get_tokens()).spelling
except (StopIteration, ValueError):

## CCodeConverter.transform_string_literal#param:self {post}
No tokens

## CCodeConverter.transform_string_literal#pass {lead~2}
   value = node.literal
val = [type, value]
return val

## CCodeConverter.transform_character_literal {doc}
Transformation function for character literal

            Used to get the value of the given character literal.

            Returns
            =======

            val : int
                val contains the ascii value of the character literal

            Notes
            =====

            Only for cases where character is assigned to a integer value,
            since character literal is not in SymPy AST

            

## CCodeConverter.transform_character_literal#try/assign:value/arg:node.get_tokens() {post}
No tokens

## CCodeConverter.transform_cxx_bool_literal_expr {doc}
Transformation function for boolean literal

            Used to get the value of the given boolean literal.

            Returns
            =======

            value : bool
                value contains the boolean value of the variable

            

## CCodeConverter.transform_unexposed_decl {doc}
Transformation function for unexposed declarations

## CCodeConverter.transform_unexposed_expr {doc}
Transformation function for unexposed expression

            Unexposed expressions are used to wrap float, double literals and
            expressions

            Returns
            =======

            expr : Codegen AST Node
                the result from the wrapped expression

            None : NoneType
                No childs are found for the node

            Raises
            ======

            ValueError if the expression contains multiple children

            

## CCodeConverter.transform_unexposed_expr#try~1 {lead}
Ignore unexposed nodes; pass whatever is the first
(and should be only) child unaltered.

## CCodeConverter.transform_decl_ref_expr {doc}
Returns the name of the declaration reference

## CCodeConverter.transform_call_expr {doc}
Transformation function for a call expression

            Used to create function call nodes for the function calls present
            in the C code

            Returns
            =======

            FunctionCall : Codegen AST Node
                FunctionCall node with parameters if any parameters are present

            

## CCodeConverter.transform_return_stmt {doc}
Returns the Return Node for a return statement

## CCodeConverter.transform_compound_stmt {doc}
Transformation function for compond statemets

            Returns
            =======

            expr : list
                list of Nodes for the expressions present in the statement

            None : NoneType
                if the compound statement is empty

            

## CCodeConverter.transform_decl_stmt {doc}
Transformation function for declaration statements

            These statements are used to wrap different kinds of declararions
            like variable or function declaration
            The function calls the transformer function for the child of the
            given node

            Returns
            =======

            statement : Codegen AST Node
                contains the node returned by the children node for the type of
                declaration

            Raises
            ======

            ValueError if multiple children present

            

## CCodeConverter.transform_paren_expr {doc}
Transformation function for Parenthesized expressions

            Returns the result from its children nodes

            

## CCodeConverter.transform_compound_assignment_operator {doc}
Transformation function for handling shorthand operators

            Returns
            =======

            augmented_assignment_expression: Codegen AST node
                    shorthand assignment expression represented as Codegen AST

            Raises
            ======

            NotImplementedError
                If the shorthand operator for bitwise operators
                (~=, ^=, &=, |=, <<=, >>=) is encountered

            

## CCodeConverter.transform_unary_operator {doc}
Transformation function for handling unary operators

            Returns
            =======

            unary_expression: Codegen AST node
                    simplified unary expression represented as Codegen AST

            Raises
            ======

            NotImplementedError
                If dereferencing operator(*), address operator(&) or
                bitwise NOT operator(~) is encountered

            

## CCodeConverter.transform_unary_operator#assign:operators_list {lead}
supported operators list

## CCodeConverter.transform_unary_operator#if:tokens[0].spelling in operators_list {lead}
it can be either pre increment/decrement or any other operator from the list

## CCodeConverter.transform_unary_operator#if:tokens[0].spelling in operators_list/if:isinstance(child, str) {lead}
(decl_ref) e.g.; int a = ++b; or simply ++b;

## CCodeConverter.transform_unary_operator#if:tokens[0].spelling in operators_list/if:isinstance(child, str)/else {lead}
e.g.; int a = -1; or int b = -(1 + 2);

## CCodeConverter.transform_unary_operator#if:tokens[0].spelling in operators_list/elif:tokens[1].spelling in ['++', '--'] {lead}
it can be either post increment/decrement
since variable name is obtained in token[0].spelling

## CCodeConverter.transform_binary_operator {doc}
Transformation function for handling binary operators

            Returns
            =======

            binary_expression: Codegen AST node
                    simplified binary expression represented as Codegen AST

            Raises
            ======

            NotImplementedError
                If a bitwise operator or
                unary operator(which is a child of any binary
                operator in Clang AST) is encountered

            

## CCodeConverter.transform_binary_operator#assign:tokens {lead}
get all the tokens of assignment
and store it in the tokens list

## CCodeConverter.transform_binary_operator#assign:operators_list {lead}
supported operators list

## CCodeConverter.transform_binary_operator#assign:combined_variables_stack {lead}
this stack will contain variable content
and type of variable in the rhs

## CCodeConverter.transform_binary_operator#assign:operators_stack {lead}
this stack will contain operators
to be processed in the rhs

## CCodeConverter.transform_binary_operator#for:token in tokens {lead}
iterate through every token

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION {lead}
token is either '(', ')' or
any of the supported operators from the operator list

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '(' {lead}
push '(' to the operators stack

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling == ')'/while:operators_stack and operators_stack[-1] != '(' {lead}
keep adding the expression to the
combined variables stack unless
'(' is found

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling == ')'/call:operators_stack.pop {lead}
pop '('

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling in operators_list {lead}
token is an operator (supported)

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling in operators_list/call:operators_stack.append {lead}
push current operator

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling in ['&', '|', '^', '<<', '>>'] {lead}
token is a bitwise operator

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/if:token.spelling == '('/elif:token.spelling in ['&=', '|=', '^=', '<<=', '>>='] {lead}
token is a shorthand bitwise operator

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/elif:token.kind == cin.TokenKind.IDENTIFIER {lead}
token is an identifier(variable)

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/elif:token.kind == cin.TokenKind.LITERAL {lead}
token is a literal

## CCodeConverter.transform_binary_operator#for:token in tokens/if:token.kind == cin.TokenKind.PUNCTUATION/elif:token.kind == cin.TokenKind.KEYWORD and token.spelling in ['true', 'false'] {lead}
token is a keyword, either true or false

## CCodeConverter.transform_binary_operator#while:operators_stack {lead}
process remaining operators

## CCodeConverter.priority_of {doc}
To get the priority of given operator

## CCodeConverter.perform_operation {doc}
Performs operation supported by the SymPy core

            Returns
            =======

            combined_variable: list
                contains variable content and type of variable

            

## CCodeConverter.get_expr_for_operand {doc}
Gives out SymPy Codegen AST node

            AST node returned is corresponding to
            combined variable passed.Combined variable contains
            variable content and type of variable

            

## CCodeConverter.transform_null_stmt {doc}
Handles Null Statement and returns None

## CCodeConverter.transform_while_stmt {doc}
Transformation function for handling while statement

            Returns
            =======

            while statement : Codegen AST Node
                contains the while statement node having condition and
                statement block

            

## parse_c {doc}
Function for converting a C source code

    The function reads the source code present in the given file and parses it
    to give out SymPy Expressions

    Returns
    =======

    src : list
        List of Python expression strings

    
