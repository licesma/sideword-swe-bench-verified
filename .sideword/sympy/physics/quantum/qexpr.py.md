---
style: plain
---

## QuantumError {lead}
-----------------------------------------------------------------------------
Error handling
-----------------------------------------------------------------------------

## __qsympify_sequence_helper {doc}

       Helper function for _qsympify_sequence
       This function does the actual work.
    

## __qsympify_sequence_helper#if:not is_sequence(seq) {lead}
base case. If not a list, do Sympification

## __qsympify_sequence_helper#if:isinstance(seq, QExpr) {lead}
base condition, when seq is QExpr and also
is iterable.

## __qsympify_sequence_helper#assign:result {lead}
if list, recurse on each item in the list

## QExpr {lead}
-----------------------------------------------------------------------------
Basic Quantum Expression from which all objects descend
-----------------------------------------------------------------------------

## QExpr {doc}
A base class for all quantum object like operators and states.

## QExpr.__slots__ {lead~1}
In sympy, slots are for instance attributes that are computed
dynamically by the __new__ method. They are not part of args, but they
derive from args.

## QExpr.__slots__ {lead~2}
The Hilbert space a quantum Object belongs to.

## QExpr._label_separator {lead}
The separator used in printing the label.

## QExpr.__new__#assign:args {lead}
First compute args and call Expr.__new__ to create the instance

## QExpr.__new__#assign:inst.hilbert_space {lead}
Now set the slots on the instance

## QExpr._new_rawargs {doc}
Create new instance of this class with hilbert_space and args.

        This is used to bypass the more complex logic in the ``__new__``
        method in cases where you already have the exact ``hilbert_space``
        and ``args``. This should be used when you are positive these
        arguments are valid, in their final, proper form and want to optimize
        the creation of the object.
        

## QExpr.label#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## QExpr.label {doc}
The label is the unique set of identifiers for the object.

        Usually, this will include all of the information about the state
        *except* the time (in the case of time-dependent objects).

        This must be a tuple, rather than a Tuple.
        

## QExpr.label#if:len(self.args) == 0 {trail}
If there is no label specified, return the default

## QExpr.default_args {doc}
If no arguments are specified, then this will return a default set
        of arguments to be run through the constructor.

        NOTE: Any classes that override this MUST return a tuple of arguments.
        Should be overidden by subclasses to specify the default arguments for kets and operators
        

## QExpr._eval_adjoint {lead}
-------------------------------------------------------------------------
_eval_* methods
-------------------------------------------------------------------------

## QExpr._eval_args {doc}
Process the args passed to the __new__ method.

        This simply runs args through _qsympify_sequence.
        

## QExpr._eval_hilbert_space {doc}
Compute the Hilbert space instance from the args.
        

## QExpr._print_sequence {lead~1}
-------------------------------------------------------------------------
Printing
-------------------------------------------------------------------------

## QExpr._print_sequence {lead~2}
Utilities for printing: these operate on raw sympy objects

## QExpr._print_subscript_pretty {lead}
Utilities for printing: these operate prettyForm objects

## QExpr._print_label {lead}
Printing of labels (i.e. args)

## QExpr._print_label {doc}
Prints the label of the QExpr

        This method prints self.label, using self._label_separator to separate
        the elements. This method should not be overridden, instead, override
        _print_contents to change printing behavior.
        

## QExpr._print_contents {lead}
Printing of contents (default to label)

## QExpr._print_contents {doc}
Printer for contents of QExpr

        Handles the printing of any unique identifying contents of a QExpr to
        print as its contents, such as any variables or quantum numbers. The
        default is to print the label, which is almost always the args. This
        should not include printing of any brackets or parenteses.
        

## QExpr._sympystr {lead}
Main printing methods

## QExpr._sympystr {doc}
Default printing behavior of QExpr objects

        Handles the default printing of a QExpr. To add other things to the
        printing of the object, such as an operator name to operators or
        brackets to states, the class should override the _print/_pretty/_latex
        functions directly and make calls to _print_contents where appropriate.
        This allows things like InnerProduct to easily control its printing the
        printing of contents.
        

## QExpr.doit {lead}
-------------------------------------------------------------------------
Methods from Basic and Expr
-------------------------------------------------------------------------

## QExpr._eval_rewrite#if:pattern is None or isinstance(self, pattern) {lead}
TODO: Make Basic.rewrite use hints in evaluating
self.rule(*args, **hints), not having hints breaks spin state
(un)coupling on rewrite

## QExpr._represent_default_basis {lead}
-------------------------------------------------------------------------
Represent
-------------------------------------------------------------------------

## QExpr._represent {doc}
Represent this object in a given basis.

        This method dispatches to the actual methods that perform the
        representation. Subclases of QExpr should define various methods to
        determine how the object will be represented in various bases. The
        format of these methods is::

            def _represent_BasisName(self, basis, **options):

        Thus to define how a quantum object is represented in the basis of
        the operator Position, you would define::

            def _represent_Position(self, basis, **options):

        Usually, basis object will be instances of Operator subclasses, but
        there is a chance we will relax this in the future to accomodate other
        types of basis sets that are not associated with an operator.

        If the ``format`` option is given it can be ("sympy", "numpy",
        "scipy.sparse"). This will ensure that any matrices that result from
        representing the object are returned in the appropriate matrix format.

        Parameters
        ==========

        basis : Operator
            The Operator whose basis functions will be used as the basis for
            representation.
        options : dict
            A dictionary of key/value pairs that give options and hints for
            the representation, such as the number of basis functions to
            be used.
        

## QExpr._represent#assign:format {lead}
If we get a matrix representation, convert it to the right format.

## split_commutative_parts {doc}
Split into commutative and non-commutative parts.

## split_qexpr_parts {doc}
Split an expression into Expr and noncommutative QExpr parts.

## dispatch_method {doc}
Dispatch a method to the proper handlers.

## dispatch_method#if:hasattr(self, method_name)/assign:result {lead}
This can raise and we will allow it to propagate.
