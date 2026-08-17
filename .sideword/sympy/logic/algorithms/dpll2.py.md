---
style: plain
---

## <module> {doc}
Implementation of DPLL algorithm

Features:
  - Clause learning
  - Watch literal scheme
  - VSIDS heuristic

References:
  - https://en.wikipedia.org/wiki/DPLL_algorithm


## dpll_satisfiable#if:{0} in expr.data {lead}
Return UNSAT when False (encoded as 0) is present in the CNF

## dpll_satisfiable#try/except:StopIteration {post}
Uncomment to confirm the solution is valid (hitting set for the clauses)
else:

## dpll_satisfiable#try/except:StopIteration/return {post~1}
for cls in clauses_int_repr:

## dpll_satisfiable#try/except:StopIteration/return {post~2}
assert solver.var_settings.intersection(cls)

## SATSolver {doc}

    Class for representing a SAT solver capable of
     finding a model to a boolean theory in conjunctive
     normal form.
    

## SATSolver.heur_clause_added {post}
Note: Uncomment this if/when clause learning is enabled
self.update_functions.append(self._vsids_decay)

## SATSolver.levels {lead}
Create the base level

## SATSolver.num_decisions {lead}
Keep stats

## SATSolver._initialize_variables {doc}
Set up the variable data structures needed.

## SATSolver._initialize_clauses {doc}
Set up the clause data structures needed.

        For each clause, the following changes are made:
        - Unit clauses are queued for propagation right away.
        - Non-unit clauses have their first and last literals set as sentinels.
        - The number of clauses a literal appears in is computed.
        

## SATSolver._initialize_clauses#for:i in range(len(self.clauses))/if:1 == len(self.clauses[i]) {lead}
Handle the unit clauses

## SATSolver._find_model#assign:flip_var {lead}
We use this variable to keep track of if we should flip a
 variable setting in successive rounds

## SATSolver._find_model#call:self._simplify {lead}
Check if unit prop says the theory is unsat right off the bat

## SATSolver._find_model#while:True {lead}
While the theory still has clauses remaining

## SATSolver._find_model#while:True/if:self.num_decisions % self.INTERVAL == 0 {lead}
Perform cleanup / fixup at regular intervals

## SATSolver._find_model#while:True/if:flip_var/assign:flip_var {lead}
We have just backtracked and we are trying to opposite literal

## SATSolver._find_model#while:True/if:flip_var/else/assign:lit {lead}
Pick a literal to set

## SATSolver._find_model#while:True/if:flip_var/else/if:0 == lit {lead}
Stopping condition for a satisfying theory

## SATSolver._find_model#while:True/if:flip_var/else/call:self.levels.append {lead}
Start the new decision level

## SATSolver._find_model#while:True/call:self._assign_literal {lead}
Assign the literal, updating the clauses it satisfies

## SATSolver._find_model#while:True/call:self._simplify {lead}
_simplify the theory

## SATSolver._find_model#while:True/if:self.is_unsatisfied {lead}
Check if we've made the theory unsat

## SATSolver._find_model#while:True/if:self.is_unsatisfied/while:self._current_level.flipped {lead}
We unroll all of the decisions until we can flip a literal

## SATSolver._find_model#while:True/if:self.is_unsatisfied/while:self._current_level.flipped/if:1 == len(self.levels) {lead}
If we've unrolled all the way, the theory is unsat

## SATSolver._find_model#while:True/if:self.is_unsatisfied/call:self.add_learned_clause {lead}
Detect and add a learned clause

## SATSolver._find_model#while:True/if:self.is_unsatisfied/assign:flip_lit {lead}
Try the opposite setting of the most recent decision

## SATSolver._current_level#decorator:property {lead}
\#######################
   Helper Methods    #
\#######################

## SATSolver._assign_literal#for:cls in sentinel_list/if:not self._clause_sat(cls)/if:other_sentinel {lead}
Check if no sentinel update exists

## SATSolver._undo#for:lit in self._current_level.var_settings {lead}
Undo the variable settings

## SATSolver._undo#call:self.levels.pop {lead}
Pop the level off the stack

## SATSolver#expr:""" Propagation methods should attempt to soundly simplify the boolean theory, and return True if any simplification occurred and False otherwise. """ {lead}
\########################
     Propagation      #
\########################

## SATSolver._unit_prop {doc}
Perform unit propagation on the current theory.

## SATSolver._pure_literal {doc}
Look for pure literals and assign them when found.

## SATSolver._vsids_init {lead}
\########################
     Heuristics       #
\########################

## SATSolver._vsids_init {doc}
Initialize the data structures needed for the VSIDS heuristic.

## SATSolver._vsids_decay#for:lit in self.lit_scores.keys() {lead}
We divide every literal score by 2 for a decay factor
 Note: This doesn't change the heap property

## SATSolver._vsids_calculate#while:self.variable_set[abs(self.lit_heap[0][1])] {lead}
Clean out the front of the heap as long the variables are set

## SATSolver._vsids_lit_assigned {doc}
Handle the assignment of a literal for the VSIDS heuristic.

## SATSolver._simple_add_learned_clause {lead}
\#######################
  Clause Learning    #
\#######################

## SATSolver._simple_clean_clauses {doc}
Clean up learned clauses.

## Level {doc}

    Represents a single level in the DPLL algorithm, and contains
    enough information for a sound backtracking procedure.
    
