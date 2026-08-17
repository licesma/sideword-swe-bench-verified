---
style: plain
---

## _set_converter {doc}

    Helper function for converting list/tuple/set to Set.
    If parameter is not an instance of list/tuple/set then
    no operation is performed.

    Returns
    =======

    Set
        The argument converted to Set.


    Raises
    ======

    TypeError
        If the argument is not an instance of list/tuple/set.
    

## _state_converter {doc}

    Helper function for converting list/tuple/set/Range/Tuple/FiniteSet
    to tuple/Range.
    

## _state_converter#if:isinstance(itr, (Tuple, set, FiniteSet))/elif:isinstance(itr, (list, tuple))/if:len(set(itr)) != len(itr) {lead}
check if states are unique

## _state_converter#if:isinstance(itr, (Tuple, set, FiniteSet))/elif:isinstance(itr, Range)/try {lead}
the only ordered set in SymPy I know of
try to convert to tuple

## _sym_sympify {doc}

    Converts an arbitrary expression to a type that can be used inside SymPy.
    As generally strings are unwise to use in the expressions,
    it returns the Symbol of argument if the string type argument is passed.

    Parameters
    =========

    arg: The parameter to be converted to be used in SymPy.

    Returns
    =======

    The converted parameter.

    

## StochasticProcess {doc}

    Base class for all the stochastic processes whether
    discrete or continuous.

    Parameters
    ==========

    sym: Symbol or str
    state_space: Set
        The state space of the stochastic process, by default S.Reals.
        For discrete sets it is zero indexed.

    See Also
    ========

    DiscreteTimeStochasticProcess
    

## StochasticProcess.__call__ {doc}

        Overridden in ContinuousTimeStochasticProcess.
        

## StochasticProcess.__getitem__ {doc}

        Overridden in DiscreteTimeStochasticProcess.
        

## StochasticProcess.joint_distribution {doc}

        Computes the joint distribution of the random indexed variables.

        Parameters
        ==========

        args: iterable
            The finite list of random indexed variables/the key of a stochastic
            process whose joint distribution has to be computed.

        Returns
        =======

        JointDistribution
            The joint distribution of the list of random indexed variables.
            An unevaluated object is returned if it is not possible to
            compute the joint distribution.

        Raises
        ======

        ValueError: When the arguments passed are not of type RandomIndexSymbol
        or Number.
        

## DiscreteTimeStochasticProcess {doc}

    Base class for all discrete stochastic processes.
    

## DiscreteTimeStochasticProcess.__getitem__ {doc}

        For indexing discrete time stochastic processes.

        Returns
        =======

        RandomIndexedSymbol
        

## ContinuousTimeStochasticProcess {doc}

    Base class for all continuous time stochastic process.
    

## ContinuousTimeStochasticProcess.__call__ {doc}

        For indexing continuous time stochastic processes.

        Returns
        =======

        RandomIndexedSymbol
        

## TransitionMatrixOf {doc}

    Assumes that the matrix is the transition matrix
    of the process.
    

## GeneratorMatrixOf {doc}

    Assumes that the matrix is the generator matrix
    of the process.
    

## MarkovProcess {doc}

    Contains methods that handle queries
    common to Markov processes.
    

## MarkovProcess.number_of_states {doc}

        The number of states in the Markov Chain.
        

## MarkovProcess._state_index {doc}

        Returns state index as Range.
        

## MarkovProcess._sanity_checks#if:(state_space is None) and (trans_probs is None) {lead}
Try to never have None as state_space or trans_probs.
This helps a lot if we get it done at the start.

## MarkovProcess._sanity_checks#if:(state_space is None) and (trans_probs is None)/else/if:isinstance(state_space, Range) {lead}
Range object doesn't want to give a symbolic size
so we do it ourselves.

## MarkovProcess._extract_information {doc}

        Helper function to extract information, like,
        transition matrix/generator matrix, state space, etc.
        

## MarkovProcess._check_trans_probs {doc}

        Helper function for checking the validity of transition
        probabilities.
        

## MarkovProcess._work_out_state_index {doc}

        Helper function to extract state space if there
        is a random symbol in the given condition.
        

## MarkovProcess._work_out_state_index#if:given_condition != None {lead}
if given condition is None, then there is no need to work out
state_space from random variables

## MarkovProcess._work_out_state_index#assign:sym_cond {lead}
`not None` is `True`. So the old test fails for symbolic sizes.
Need to build the statement differently.

## MarkovProcess._preprocess {doc}

        Helper function for pre-processing the information.
        

## MarkovProcess._preprocess#if:not evaluate {trail}
avoid pre-processing if the result is not to be evaluated

## MarkovProcess._preprocess#assign:trans_probs, state_index, given_condition {lead}
extracting transition matrix and state space

## MarkovProcess._preprocess#if:trans_probs is None or given_condition is None {lead}
given_condition does not have sufficient information
for computations

## MarkovProcess._preprocess#if:trans_probs is None or given_condition is None/else/if:isinstance(self, DiscreteMarkovChain) {lead}
checking transition probabilities

## MarkovProcess._preprocess#if:trans_probs is None or given_condition is None/else/assign:state_index {lead}
working out state space

## MarkovProcess.probability {doc}

        Handles probability queries for Markov process.

        Parameters
        ==========

        condition: Relational
        given_condition: Relational/And

        Returns
        =======
        Probability
            If the information is not sufficient.
        Expr
            In all other cases.

        Note
        ====
        Any information passed at the time of query overrides
        any information passed at the time of object creation like
        transition probabilities, state space.
        Pass the transition matrix using TransitionMatrixOf,
        generator matrix using GeneratorMatrixOf and state space
        using StochasticStateSpaceOf in given_condition using & or And.
        

## MarkovProcess._symbolic_probability#if:isinstance(condition, Relational) {lead}
Function to calculate probability for queries with symbols

## MarkovProcess.expectation {doc}

        Handles expectation queries for markov process.

        Parameters
        ==========

        expr: RandomIndexedSymbol, Relational, Logic
            Condition for which expectation has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        condition: Relational, Logic
            The given conditions under which computations should be done.

        Returns
        =======

        Expectation
            Unevaluated object if computations cannot be done due to
            insufficient information.
        Expr
            In all other cases when the computations are successful.

        Note
        ====

        Any information passed at the time of query overrides
        any information passed at the time of object creation like
        transition probabilities, state space.

        Pass the transition matrix using TransitionMatrixOf,
        generator matrix using GeneratorMatrixOf and state space
        using StochasticStateSpaceOf in given_condition using & or And.
        

## MarkovProcess.expectation#if:isinstance(expr, Expr) and isinstance(condition, Eq) and len(rvs) == 1/assign:condition {lead}
handle queries similar to E(f(X[i]), Eq(X[i-m], <some-state>))

## DiscreteMarkovChain.transition_probabilities {doc}

        Transition probabilities of discrete Markov chain,
        either an instance of Matrix or MatrixSymbol.
        

## DiscreteMarkovChain.communication_classes#assign:V {lead}
begin Tarjan's algorithm

## DiscreteMarkovChain.communication_classes#assign:E {lead}
don't use state names. Rather use state
indexes since we use them for matrix
indexing here and later onward

## DiscreteMarkovChain.communication_classes#assign:classes~1/arg:(V, E)/item:V {post}
end Tarjan's algorithm

## DiscreteMarkovChain.communication_classes#for:class_ in classes/assign:submatrix {lead}
begin recurrent check (similar to self._check_trans_probs())

## DiscreteMarkovChain.communication_classes#for:class_ in classes/assign:submatrix/item:class_~1 {trail}
get the submatrix with those states

## DiscreteMarkovChain.communication_classes#for:class_ in classes/call:recurrence.append/arg:is_recurrent {post}
end recurrent check

## DiscreteMarkovChain.communication_classes#for:class_ in classes/assign:non_tree_edge_values {lead}
begin breadth-first search

## DiscreteMarkovChain.communication_classes#for:class_ in classes/assign:done {trail}
imitate a do-while loop

## DiscreteMarkovChain.communication_classes#for:class_ in classes/while:not done {trail}
runs at most len(class_) times

## DiscreteMarkovChain.communication_classes#for:class_ in classes/while:not done/for:i in newly_visited {lead}
this loop and the while loop above run a combined len(class_) number of times.
so this triple nested loop runs through each of the n states once.

## DiscreteMarkovChain.communication_classes#for:class_ in classes/while:not done/for:i in newly_visited/assign:newly_visited {lead}
the loop below runs len(class_) number of times
complexity is around about O(n * avg(len(class_)))

## DiscreteMarkovChain.communication_classes#for:class_ in classes/assign:positive_ntev {lead}
igcd needs at least 2 arguments

## DiscreteMarkovChain.communication_classes#for:class_ in classes/if:len(positive_ntev) == 0/else {post}
end breadth-first search

## DiscreteMarkovChain.communication_classes#assign:classes~2 {lead}
convert back to the user's state names

## DiscreteMarkovChain.fundamental_matrix {doc}

        Each entry fundamental matrix can be interpreted as
        the expected number of times the chains is in state j
        if it started in state i.

        References
        ==========

        .. [1] https://lips.cs.princeton.edu/the-fundamental-matrix-of-a-finite-markov-chain/

        

## DiscreteMarkovChain.fundamental_matrix#if:Q.shape[0] > 0 {trail}
if non-ergodic

## DiscreteMarkovChain.fundamental_matrix#if:Q.shape[0] > 0/else {trail}
if ergodic

## DiscreteMarkovChain.absorbing_probabilities {doc}

        Computes the absorbing probabilities, i.e.
        the ij-th entry of the matrix denotes the
        probability of Markov chain being absorbed
        in state j starting from state i.
        

## DiscreteMarkovChain.is_regular#if:len(tuples) == 0/return {trail}
not defined for a 0x0 matrix

## DiscreteMarkovChain.is_ergodic#if:len(tuples) == 0/return {trail}
not defined for a 0x0 matrix

## DiscreteMarkovChain.stationary_distribution#if:isinstance(trans_probs, MatrixSymbol) {lead}
symbolic matrix version

## DiscreteMarkovChain.stationary_distribution#assign:a {lead}
numeric matrix version

## DiscreteMarkovChain.fixed_row_vector {doc}

        A wrapper for ``stationary_distribution()``.
        

## DiscreteMarkovChain.limiting_distribution {doc}

        The fixed row vector is the limiting
        distribution of a discrete Markov chain.
        

## DiscreteMarkovChain.sample {doc}

        Returns
        =======

        sample: iterator object
            iterator object containing the sample

        

## ContinuousMarkovChain.transition_probabilities#if:isinstance(gen_mat, (Matrix, ImmutableMatrix)) and gen_mat.is_diagonalizable()/assign:Q, D {lead}
for faster computation use diagonalized generator matrix

## BernoulliProcess.expectation {doc}

        Computes expectation.

        Parameters
        ==========

        expr : RandomIndexedSymbol, Relational, Logic
            Condition for which expectation has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        condition : Relational, Logic
            The given conditions under which computations should be done.

        Returns
        =======

        Expectation of the RandomIndexedSymbol.

        

## BernoulliProcess.probability {doc}

        Computes probability.

        Parameters
        ==========

        condition : Relational
                Condition for which probability has to be computed. Must
                contain a RandomIndexedSymbol of the process.
        given_condition : Relational, Logic
                The given conditions under which computations should be done.

        Returns
        =======

        Probability of the condition.

        

## _SubstituteRV {doc}

    Internal class to handle the queries of expectation and probability
    by substitution.
    

## _SubstituteRV._rvindexed_subs {doc}

        Substitutes the RandomIndexedSymbol with the RandomSymbol with
        same name, distribution and probability as RandomIndexedSymbol.

        Parameters
        ==========

        expr: RandomIndexedSymbol, Relational, Logic
            Condition for which expectation has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        condition: Relational, Logic
            The given conditions under which computations should be done.

        

## _SubstituteRV._rvindexed_subs#if:len(rvs_expr) != 0/for:rv in rvs_expr/if:isinstance(rv, RandomIndexedSymbol)/assign:newrv/arg:rv {trail}
substitute with equivalent simple rv

## _SubstituteRV._expectation {doc}

        Internal method for computing expectation of indexed RV.

        Parameters
        ==========

        expr: RandomIndexedSymbol, Relational, Logic
            Condition for which expectation has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        condition: Relational, Logic
            The given conditions under which computations should be done.

        Returns
        =======

        Expectation of the RandomIndexedSymbol.

        

## _SubstituteRV._expectation#if:new_expr.is_Add {trail}
As E is Linear

## _SubstituteRV._probability {doc}

        Internal method for computing probability of indexed RV

        Parameters
        ==========

        condition: Relational
                Condition for which probability has to be computed. Must
                contain a RandomIndexedSymbol of the process.
        given_condition: Relational/And
                The given conditions under which computations should be done.

        Returns
        =======

        Probability of the condition.

        

## _SubstituteRV._probability#if:new_givencondition is not None {trail}
If there is a condition

## _SubstituteRV._probability#if:new_givencondition is not None/return {lead}
Recompute on new conditional expr

## get_timerv_swaps#if:isinstance(condition, (And, Or))/else {trail}
single condition

## get_timerv_swaps#for:expr_sym in expr_syms/for:arg in given_cond_args/if:arg.has(expr_sym.key) and isinstance(expr_sym.key, Symbol)/if:diff_key == oo/elif:diff_key == S.Zero {trail}
has singleton set

## CountingProcess {doc}

    This class handles the common methods of the Counting Processes
    such as Poisson, Wiener and Gamma Processes
    

## CountingProcess.expectation {doc}

        Computes expectation

        Parameters
        ==========

        expr: RandomIndexedSymbol, Relational, Logic
            Condition for which expectation has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        condition: Relational, Boolean
            The given conditions under which computations should be done, i.e,
            the intervals on which each variable time stamp in expr is defined

        Returns
        =======

        Expectation of the given expr

        

## CountingProcess.expectation#if:condition is not None/assign:intervals, rv_swap/arg:expr {post}
they are independent when they have non-overlapping intervals

## CountingProcess._solve_numerical#assign:args_list {lead}
sort the args based on timestamp to get the independent increments in
each segment using all the condition args as well as given_condition args

## CountingProcess._solve_numerical#for:i in range(len(args_list) - 1)/if:curr.args[1] > nex.args[1] {trail}
impossible condition so return 0

## CountingProcess.probability {doc}

        Computes probability.

        Parameters
        ==========

        condition: Relational
            Condition for which probability has to be computed. Must
            contain a RandomIndexedSymbol of the process.
        given_condition: Relational, Boolean
            The given conditions under which computations should be done, i.e,
            the intervals on which each variable time stamp in expr is defined

        Returns
        =======

        Probability of the condition

        

## CountingProcess.probability#if:not all(arg.args[0].key.is_number for arg in cond_args) {lead}
check that condition args are numeric or not

## CountingProcess.probability#if:given_condition is not None/if:given_condition.has(Contains) {lead}
check that given condition args are numeric or not

## CountingProcess.probability#if:given_condition is not None/if:check_numeric and check_given_numeric {lead}
Handle numerical queries

## CountingProcess.probability#if:given_condition is not None/if:not all(arg.has(Contains) for arg in given_cond_args) {lead}
No numeric queries, go by Contains?... then check that all the
given condition are in form of `Contains`

## CountingProcess.probability#if:given_condition is not None/if:len(intervals) == 1 or all(Intersection(*intv_comb) == EmptySet for intv_comb in itertools.combinations(intervals, 2)) {lead}
they are independent when they have non-overlapping intervals
