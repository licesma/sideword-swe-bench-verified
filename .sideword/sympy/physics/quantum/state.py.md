---
style: plain
---

## <module> {doc}
Dirac notation for states.

## _lbracket {lead~1}
-----------------------------------------------------------------------------
States, bras and kets.
-----------------------------------------------------------------------------

## _lbracket {lead~2}
ASCII brackets

## _lbracket_ucode {lead}
Unicode brackets
MATHEMATICAL ANGLE BRACKETS

## _straight_bracket_ucode {lead}
LIGHT VERTICAL BAR

## StateBase {lead~1}
Other options for unicode printing of <, > and | for Dirac notation.

## StateBase {lead~2}
LEFT-POINTING ANGLE BRACKET
_lbracket = "\u2329"
_rbracket = "\u232A"

## StateBase {lead~3}
LEFT ANGLE BRACKET
_lbracket = "\u3008"
_rbracket = "\u3009"

## StateBase {lead~4}
VERTICAL LINE
_straight_bracket = "\u007C"

## StateBase {doc}
Abstract base class for general abstract states in quantum mechanics.

    All other state classes defined will need to inherit from this class. It
    carries the basic structure for all other states such as dual, _eval_adjoint
    and label.

    This is an abstract base class and you should not instantiate it directly,
    instead use State.
    

## StateBase._operators_to_state {doc}
 Returns the eigenstate instance for the passed operators.

        This method should be overridden in subclasses. It will handle being
        passed either an Operator instance or set of Operator instances. It
        should return the corresponding state INSTANCE or simply raise a
        NotImplementedError. See cartesian.py for an example.
        

## StateBase._state_to_operators {doc}
 Returns the operators which this state instance is an eigenstate
        of.

        This method should be overridden in subclasses. It will be called on
        state instances and be passed the operator classes that we wish to make
        into instances. The state instance will then transform the classes
        appropriately, or raise a NotImplementedError if it cannot return
        operator instances. See cartesian.py for examples,
        

## StateBase.operators {doc}
Return the operator(s) that this state is an eigenstate of

## StateBase.operators#import:.operatorset/item:state_to_operators {trail}
import internally to avoid circular import errors

## StateBase.dual#decorator:property {lead}
-------------------------------------------------------------------------
Dagger/dual
-------------------------------------------------------------------------

## StateBase.dual {doc}
Return the dual state of this one.

## StateBase.dual_class {doc}
Return the class used to construct the dual.

## StateBase._eval_adjoint {doc}
Compute the dagger of this state using the dual.

## StateBase._pretty_brackets {lead}
-------------------------------------------------------------------------
Printing
-------------------------------------------------------------------------

## StateBase._pretty_brackets#param:self {post}
Return pretty printed brackets for the state
Ideally, this could be done by pform.parens but it does not support the angled < and >

## StateBase._pretty_brackets#if:use_unicode {lead}
Setup for unicode vs ascii

## StateBase._pretty_brackets#if:height == 1 {lead}
If height is 1, just return brackets

## StateBase._pretty_brackets#assign:height {lead}
Make height even

## StateBase._pretty_brackets#for:bracket in lbracket, rbracket/if:bracket in {_lbracket, _lbracket_ucode} {lead}
Create left bracket

## StateBase._pretty_brackets#for:bracket in lbracket, rbracket/if:bracket in {_lbracket, _lbracket_ucode}/elif:bracket in {_rbracket, _rbracket_ucode} {lead}
Create right bracket

## StateBase._pretty_brackets#for:bracket in lbracket, rbracket/if:bracket in {_lbracket, _lbracket_ucode}/elif:bracket in {_straight_bracket, _straight_bracket_ucode} {lead}
Create straight bracket

## StateBase._pretty#assign:pform~1 {lead}
Get brackets

## StateBase._pretty#assign:pform~2 {lead}
Put together state

## StateBase._latex#return {lead}
The extra {} brackets are needed to get matplotlib's latex
rendered to render this properly.

## KetBase {doc}
Base class for Kets.

    This class defines the dual property and the brackets for printing. This is
    an abstract base class and you should not instantiate it directly, instead
    use Ket.
    

## KetBase.__mul__ {doc}
KetBase*other

## KetBase.__rmul__ {doc}
other*KetBase

## KetBase._eval_innerproduct {lead}
-------------------------------------------------------------------------
_eval_* methods
-------------------------------------------------------------------------

## KetBase._eval_innerproduct {doc}
Evaluate the inner product between this ket and a bra.

        This is called to compute <bra|ket>, where the ket is ``self``.

        This method will dispatch to sub-methods having the format::

            ``def _eval_innerproduct_BraClass(self, **hints):``

        Subclasses should define these methods (one for each BraClass) to
        teach the ket how to take inner products with bras.
        

## KetBase._apply_operator {doc}
Apply an Operator to this Ket.

        This method will dispatch to methods having the format::

            ``def _apply_operator_OperatorName(op, **options):``

        Subclasses should define these methods (one for each OperatorName) to
        teach the Ket how operators act on it.

        Parameters
        ==========

        op : Operator
            The Operator that is acting on the Ket.
        options : dict
            A dict of key/value pairs that control how the operator is applied
            to the Ket.
        

## BraBase {doc}
Base class for Bras.

    This class defines the dual property and the brackets for printing. This
    is an abstract base class and you should not instantiate it directly,
    instead use Bra.
    

## BraBase.__mul__ {doc}
BraBase*other

## BraBase.__rmul__ {doc}
other*BraBase

## BraBase._represent {doc}
A default represent that uses the Ket's version.

## State {doc}
General abstract quantum state used as a base class for Ket and Bra.

## TimeDepState {lead}
-----------------------------------------------------------------------------
Time dependent states, bras and kets.
-----------------------------------------------------------------------------

## TimeDepState {doc}
Base class for a general time-dependent quantum state.

    This class is used as a base class for any time-dependent state. The main
    difference between this class and the time-independent state is that this
    class takes a second argument that is the time in addition to the usual
    label argument.

    Parameters
    ==========

    args : tuple
        The list of numbers or parameters that uniquely specify the ket. This
        will usually be its symbol or its quantum numbers. For time-dependent
        state, this will include the time as the final argument.
    

## TimeDepState.default_args#decorator:classmethod {lead}
-------------------------------------------------------------------------
Initialization
-------------------------------------------------------------------------

## TimeDepState.label#decorator:property {lead}
-------------------------------------------------------------------------
Properties
-------------------------------------------------------------------------

## TimeDepState.label {doc}
The label of the state.

## TimeDepState.time {doc}
The time of the state.

## TimeDepState._print_time {lead}
-------------------------------------------------------------------------
Printing
-------------------------------------------------------------------------

## OrthogonalState {doc}
General abstract quantum state used as a base class for Ket and Bra.

## OrthogonalBra {doc}
Orthogonal Bra in quantum mechanics.
    

## Wavefunction.__new__ {lead}
Any passed tuples for coordinates and their bounds need to be
converted to Tuples before Function's constructor is called, to
avoid errors from calling is_Float in the constructor

## Wavefunction.__call__#for:v in var {lead}
If the passed value is outside the specified bounds, return 0

## Wavefunction.__call__#for:v in var/if:isinstance(args[ct], Expr) and not (lower in args[ct].free_symbols or upper in args[ct].free_symbols) {lead}
Do the comparison to limits only if the passed symbol is actually
a symbol present in the limits;
Had problems with a comparison of x > L

## Wavefunction.__call__#for:symbol in list(expr.free_symbols) {lead}
Allows user to make a call like f(2, 4, m=1, n=1)

## Wavefunction.is_commutative {doc}

        Override Function's is_commutative so that order is preserved in
        represented expressions
        
