---
style: plain
---

## RewritingSystem {doc}

    A class implementing rewriting systems for `FpGroup`s.

    References
    ==========
    [1] Epstein, D., Holt, D. and Rees, S. (1991).
        The use of Knuth-Bendix methods to solve the word problem in automatic groups.
        Journal of Symbolic Computation, 12(4-5), pp.397-414.

    [2] GAP's Manual on its KBMAG package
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

## RewritingSystem.rules {lead}
dictionary of reductions

## RewritingSystem.set_max {doc}

        Set the maximum number of rules that can be defined

        

## RewritingSystem.is_confluent {doc}

        Return `True` if the system is confluent

        

## RewritingSystem._add_rule {doc}

        Add the rule r1 -> r2 with no checking or futher
        deductions

        

## RewritingSystem.add_rule#if:len(s1) - len(s2) < 3 {lead}
The following is the equivalent of checking
s1 for overlaps with the implicit reductions
{g*g**-1 -> <identity>} and {g**-1*g -> <identity>}
for any generator g without installing the
redundant rules that would result from processing
the overlaps. See [1], Section 3 for details.

## RewritingSystem.add_rule#while:len(s1) - len(s2) > -1 {lead}
overlaps on the right

## RewritingSystem.add_rule#while:len(s1) - len(s2) > -1/if:len(s1) - len(s2) < 0/if:s2 not in self.rules {lead}
print("this", len(s1)-len(s2))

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
