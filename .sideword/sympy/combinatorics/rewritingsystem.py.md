---
style: google
---

## RewritingSystem {doc}

    A class implementing rewriting systems for `FpGroup`s.

    References
    ==========
    .. [1] Epstein, D., Holt, D. and Rees, S. (1991).
           The use of Knuth-Bendix methods to solve the word problem in automatic groups.
           Journal of Symbolic Computation, 12(4-5), pp.397-414.

    .. [2] GAP's Manual on its KBMAG package
           https://www.gap-system.org/Manuals/pkg/kbmag-1.5.3/doc/manual.pdf

    

## RewritingSystem.maxeqns {lead}
these values are taken from [2]

## RewritingSystem.maxeqns {trail}
max rules

## RewritingSystem.tidyint {trail}
rules before tidying

## RewritingSystem._max_exceeded {lead}
_max_exceeded is True if maxeqns is exceeded
at any point

## RewritingSystem.reduction_automaton {lead}
Reduction automaton

## RewritingSystem.rules {lead}
dictionary of reductions

## RewritingSystem.__init__#assign:generators~1 {lead}
All the transition symbols in the automaton

## RewritingSystem.__init__#assign:self.reduction_automaton~2 {lead}
Create a finite state machine as an instance of the StateMachine object

## RewritingSystem.set_max {doc}

        Set the maximum number of rules that can be defined

        

## RewritingSystem.is_confluent {doc}

        Return `True` if the system is confluent

        

## RewritingSystem._add_rule {doc}

        Add the rule r1 -> r2 with no checking or further
        deductions

        

## RewritingSystem._add_rule#if:self.reduction_automaton {lead}
Add the newly added rule to the `new_rules` dictionary.

## RewritingSystem.add_rule#if:len(s1) - len(s2) < 3 {lead}
The following is the equivalent of checking
s1 for overlaps with the implicit reductions
{g*g**-1 -> <identity>} and {g**-1*g -> <identity>}
for any generator g without installing the
redundant rules that would result from processing
the overlaps. See [1], Section 3 for details.

## RewritingSystem.add_rule#while:len(s1) - len(s2) > -1 {lead}
overlaps on the right

## RewritingSystem.add_rule#while:len(w1) - len(w2) > -1 {lead}
overlaps on the left

## RewritingSystem._remove_redundancies {doc}

        Reduce left- and right-hand sides of reduction rules
        and remove redundant equations (i.e. those for which
        lhs == rhs). If `changes` is `True`, return a set
        containing the removed keys and a set containing the
        added keys

        

## RewritingSystem.make_confluent {doc}

        Try to make the system confluent using the Knuth-Bendix
        completion algorithm

        

## RewritingSystem.make_confluent._process_overlap#if:s != t/if:check/return {lead}
system not confluent

## RewritingSystem.make_confluent#while:i < len(lhs)/assign:j {lead}
j could be i+1 to not
check each pair twice but lhs
is extended in the loop and the new
elements have to be checked with the
preceding ones. there is probably a better way
to handle this

## RewritingSystem.make_confluent#while:i < len(lhs)/while:j < len(lhs)/for:w in overlaps/if:new_keys/elif:new_keys == False/return {lead}
too many rules were added so the process
couldn't complete

## RewritingSystem.make_confluent#while:i < len(lhs)/while:j < len(lhs)/if:added > self.tidyint and not check/assign:r, a {lead}
tidy up

## RewritingSystem.make_confluent#while:i < len(lhs)/while:j < len(lhs)/if:added > self.tidyint and not check/if:r/assign:i {lead}
reset i since some elements were removed

## RewritingSystem.make_confluent#while:i < len(lhs)/while:j < len(lhs)/if:added > self.tidyint and not check/if:r1 in r/break {lead}
r1 was removed as redundant

## RewritingSystem.reduce {doc}

        Apply reduction rules to `word` excluding the reduction rule
        for the lhs equal to `exclude`

        

## RewritingSystem.reduce#assign:again {lead}
the following is essentially `eliminate_words()` code from the
`FreeGroupElement` class, the only difference being the first
"if" statement

## RewritingSystem._compute_inverse_rules {doc}

        Compute the inverse rules for a given set of rules.
        The inverse rules are used in the automaton for word reduction.

        Arguments:
            rules (dictionary): Rules for which the inverse rules are to computed.

        Returns:
            Dictionary of inverse_rules.

        

## RewritingSystem.construct_automaton {doc}

        Construct the automaton based on the set of reduction rules of the system.

        Automata Design:
        The accept states of the automaton are the proper prefixes of the left hand side of the rules.
        The complete left hand side of the rules are the dead states of the automaton.

        

## RewritingSystem._add_to_automaton {doc}

        Add new states and transitions to the automaton.

        Summary:
        States corresponding to the new rules added to the system are computed and added to the automaton.
        Transitions in the previously added states are also modified if necessary.

        Arguments:
            rules (dictionary) -- Dictionary of the newly added rules.

        

## RewritingSystem._add_to_automaton#assign:automaton_alphabet~1 {lead}
Automaton variables

## RewritingSystem._add_to_automaton#assign:all_rules {lead}
compute the inverses of all the new rules added

## RewritingSystem._add_to_automaton#assign:accept_states {lead}
Keep track of the accept_states.

## RewritingSystem._add_to_automaton#for:rule in all_rules/assign:automaton_alphabet {lead}
The symbols present in the new rules are the symbols to be verified at each state.
computes the automaton_alphabet, as the transitions solely depend upon the new states.

## RewritingSystem._add_to_automaton#for:rule in all_rules/assign:proper_prefixes[rule]~1 {lead}
Compute the proper prefixes for every rule.

## RewritingSystem._add_to_automaton#for:rule in all_rules/for:i in range (1, len_letter_word_array)/assign:elem {lead}
Add accept states.

## RewritingSystem._add_to_automaton#for:rule in all_rules/if:rule in accept_states {lead}
Check for overlaps between dead and accept states.

## RewritingSystem._add_to_automaton#for:rule in all_rules/if:rule not in self.reduction_automaton.states {lead}
Add dead states

## RewritingSystem._add_to_automaton#for:state in self.reduction_automaton.states {lead}
Add new transitions for every state.

## RewritingSystem._add_to_automaton#for:state in self.reduction_automaton.states/if:current_state_type == 's' {lead}
Transitions will be modified only when suffixes of the current_state
belongs to the proper_prefixes of the new rules.
The rest are ignored if they cannot lead to a dead state after a finite number of transisitons.

## RewritingSystem._add_to_automaton#for:state in self.reduction_automaton.states/if:current_state_type == 's'/elif:current_state_type == 'a'/for:letter in automaton_alphabet {lead}
Check if the transition to any new state in possible.

## RewritingSystem._add_to_automaton#if:len(self.reduction_automaton.automaton_alphabet) != len(automaton_alphabet) {lead}
Add transitions for new states. All symbols used in the automaton are considered here.
Ignore this if `reduction_automaton.automaton_alphabet` = `automaton_alphabet`.

## RewritingSystem.reduce_using_automaton {doc}

        Reduce a word using an automaton.

        Summary:
        All the symbols of the word are stored in an array and are given as the input to the automaton.
        If the automaton reaches a dead state that subword is replaced and the automaton is run from the beginning.
        The complete word has to be replaced when the word is read and the automaton reaches a dead state.
        So, this process is repeated until the word is read completely and the automaton reaches the accept state.

        Arguments:
            word (instance of FreeGroupElement) -- Word that needs to be reduced.

        

## RewritingSystem.reduce_using_automaton#if:self._new_rules {lead}
Modify the automaton if new rules are found.
