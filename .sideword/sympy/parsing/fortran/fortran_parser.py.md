---
style: plain
---

## ASR2PyVisitor~1 {doc}

        Visitor Class for LFortran ASR

        It is a Visitor class derived from asr.ASRVisitor which visits all the
        nodes of the LFortran ASR and creates corresponding AST node for each
        ASR node

        

## ASR2PyVisitor.__init__~1 {doc}
Initialize the Parser

## ASR2PyVisitor.visit_TranslationUnit {doc}

            Function to visit all the elements of the Translation Unit
            created by LFortran ASR
            

## ASR2PyVisitor.visit_Assignment {doc}
Visitor Function for Assignment

            Visits each Assignment is the LFortran ASR and creates corresponding
            assignment for SymPy.

            Notes
            =====

            The function currently only supports variable assignment and binary
            operation assignments of varying multitudes. Any type of numberS or
            array is not supported.

            Raises
            ======

            NotImplementedError() when called for Numeric assignments or Arrays

            

## ASR2PyVisitor.visit_Assignment#if:isinstance(node.target, asr.Variable) {lead}
TODO: Arithmatic Assignment

## ASR2PyVisitor.visit_BinOp {doc}
Visitor Function for Binary Operations

            Visits each binary operation present in the LFortran ASR like addition,
            subtraction, multiplication, division and creates the corresponding
            operation node in SymPy's AST

            In case of more than one binary operations, the function calls the
            call_visitor() function on the child nodes of the binary operations
            recursively until all the operations have been processed.

            Notes
            =====

            The function currently only supports binary operations with Variables
            or other binary operations. Numerics are not supported as of yet.

            Raises
            ======

            NotImplementedError() when called for Numeric assignments

            

## ASR2PyVisitor.visit_BinOp#assign:op {lead}
TODO: Integer Binary Operations

## ASR2PyVisitor.visit_Variable {doc}
Visitor Function for Variable Declaration

            Visits each variable declaration present in the ASR and creates a
            Symbol declaration for each variable

            Notes
            =====

            The functions currently only support declaration of integer and
            real variables. Other data types are still under development.

            Raises
            ======

            NotImplementedError() when called for unsupported data types

            

## ASR2PyVisitor.visit_Sequence {doc}
Visitor Function for code sequence

            Visits a code sequence/ block and calls the visitor function on all the
            children of the code block to create corresponding code in python

            

## ASR2PyVisitor.visit_Num {doc}
Visitor Function for Numbers in ASR

            This function is currently under development and will be updated
            with improvements in the LFortran ASR

            

## ASR2PyVisitor.visit_Num#pass {lead}
TODO:Numbers when the LFortran ASR is updated
self._py_ast.append(Integer(node.n))

## ASR2PyVisitor.visit_Function {doc}
Visitor Function for function Definitions

            Visits each function definition present in the ASR and creates a
            function definition node in the Python AST with all the elements of the
            given function

            The functions declare all the variables required as SymPy symbols in
            the function before the function definition

            This function also the call_visior_function to parse the contents of
            the function body

            

## ASR2PyVisitor.visit_Function#assign:fn_args {lead}
TODO: Return statement, variable declaration

## ASR2PyVisitor.ret_ast {doc}
Returns the AST nodes

## call_visitor {doc}
Calls the AST Visitor on the Module

    This function is used to call the AST visitor for a program or module
    It imports all the required modules and calls the visit() function
    on the given node

    Parameters
    ==========

    fort_node : LFortran ASR object
        Node for the operation for which the NodeVisitor is called

    Returns
    =======

    res_ast : list
        list of sympy AST Nodes

    

## src_to_sympy {doc}
Wrapper function to convert the given Fortran source code to SymPy Expressions

    Parameters
    ==========

    src : string
        A string with the Fortran source code

    Returns
    =======

    py_src : string
        A string with the python source code compatible with SymPy

    
