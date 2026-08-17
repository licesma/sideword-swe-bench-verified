---
style: plain
---

## <module> {doc}
This is rule-based deduction system for SymPy

The whole thing is split into two parts

 - rules compilation and preparation of tables
 - runtime inference

For rule-based inference engines, the classical work is RETE algorithm [1],
[2] Although we are not implementing it in full (or even significantly)
it's still still worth a read to understand the underlying ideas.

In short, every rule in a system of rules is one of two forms:

 - atom                     -> ...      (alpha rule)
 - And(atom1, atom2, ...)   -> ...      (beta rule)


The major complexity is in efficient beta-rules processing and usually for an
expert system a lot of effort goes into code that operates on beta-rules.


Here we take minimalistic approach to get something usable first.

 - (preparation)    of alpha- and beta- networks, everything except
 - (runtime)        FactRules.deduce_all_facts

             _____________________________________
            ( Kirr: I've never thought that doing )
            ( logic stuff is that difficult...    )
             -------------------------------------
                    o   ^__^
                     o  (oo)\_______
                        (__)\       )\/\
                            ||----w |
                            ||     ||


Some references on the topic
----------------------------

[1] https://en.wikipedia.org/wiki/Rete_algorithm
[2] http://reports-archive.adm.cs.cmu.edu/anon/1995/CMU-CS-95-113.pdf

https://en.wikipedia.org/wiki/Propositional_formula
https://en.wikipedia.org/wiki/Inference_rule
https://en.wikipedia.org/wiki/List_of_rules_of_inference


## _base_fact {doc}
Return the literal fact of an atom.

    Effectively, this merely strips the Not around a fact.
    

## transitive_closure {lead}
XXX this prepares forward-chaining rules for alpha-network

## transitive_closure {doc}

    Computes the transitive closure of a list of implications

    Uses Warshall's algorithm, as described at
    http://www.cs.hope.edu/~cusack/Notes/Notes/DiscreteMath/Warshall.pdf.
    

## deduce_alpha_implications {doc}
deduce all implications

       Description by example
       ----------------------

       given set of logic rules:

         a -> b
         b -> c

       we deduce all possible rules:

         a -> b, c
         b -> c


       implications: [] of (a,b)
       return:       {} of a -> set([b, c, ...])
    

## deduce_alpha_implications#for:a, b in full_implications/if:a == b/continue {trail}
skip a->a cyclic input

## deduce_alpha_implications#for:a, impl in res.items() {lead}
Clean up tautologies and check consistency

## apply_beta_to_alpha_route {doc}
apply additional beta-rules (And conditions) to already-built
    alpha implication tables

       TODO: write about

       - static extension of alpha-chains
       - attaching refs to beta-nodes to alpha chains


       e.g.

       alpha_implications:

       a  ->  [b, !c, d]
       b  ->  [d]
       ...


       beta_rules:

       &(b,d) -> e


       then we'll extend a's rule to the following

       a  ->  [b, !c, d, e]
    

## apply_beta_to_alpha_route#assign:seen_static_extension {lead}
static extensions to alpha rules:
A: x -> a,b   B: &(a,b) -> c  ==>  A: x -> a,b,c

## apply_beta_to_alpha_route#while:seen_static_extension/for:bcond, bimpl in beta_rules/for:x, (ximpls, bb) in x_impl.items()/if:bimpl not in x_all and bargs.issubset(x_all) {lead}
A: ... -> a   B: &(...) -> a  is non-informative

## apply_beta_to_alpha_route#while:seen_static_extension/for:bcond, bimpl in beta_rules/for:x, (ximpls, bb) in x_impl.items()/if:bimpl not in x_all and bargs.issubset(x_all)/assign:bimpl_impl {lead}
we introduced new implication - now we have to restore
completeness of the whole set.

## apply_beta_to_alpha_route#for:bidx, (bcond, bimpl) in enumerate(beta_rules) {lead}
attach beta-nodes which can be possibly triggered by an alpha-chain

## apply_beta_to_alpha_route#for:bidx, (bcond, bimpl) in enumerate(beta_rules)/for:x, (ximpls, bb) in x_impl.items()/if:bimpl in x_all {lead}
A: ... -> a   B: &(...) -> a      (non-informative)

## apply_beta_to_alpha_route#for:bidx, (bcond, bimpl) in enumerate(beta_rules)/for:x, (ximpls, bb) in x_impl.items()/if:any(Not(xi) in bargs or Not(xi) == bimpl for xi in x_all) {lead}
A: x -> a...  B: &(!a,...) -> ... (will never trigger)
A: x -> a...  B: &(...) -> !a     (will never trigger)

## rules_2prereq {doc}
build prerequisites table from rules

       Description by example
       ----------------------

       given set of logic rules:

         a -> b, c
         b -> c

       we build prerequisites (from what points something can be deduced):

         b <- a
         c <- a, b

       rules:   {} of a -> [b, c, ...]
       return:  {} of c <- [a, b, ...]

       Note however, that this prerequisites may be *not* enough to prove a
       fact. An example is 'a -> b' rule, where prereq(a) is b, and prereq(b)
       is a. That's because a=T -> b=T, and b=F -> a=F, but a=F -> b=?
    

## TautologyDetected {lead}
\###############
RULES PROVER #
\###############

## TautologyDetected {doc}
(internal) Prover uses it for reporting detected tautology

## Prover {doc}
ai - prover of logic rules

       given a set of initial rules, Prover tries to prove all possible rules
       which follow from given premises.

       As a result proved_rules are always either in one of two forms: alpha or
       beta:

       Alpha rules
       -----------

       This are rules of the form::

         a -> b & c & d & ...


       Beta rules
       ----------

       This are rules of the form::

         &(a,b,...) -> c & d & ...


       i.e. beta rules are join conditions that say that something follows when
       *several* facts are true at the same time.
    

## Prover.split_alpha_beta {doc}
split proved rules into alpha and beta chains

## Prover.split_alpha_beta#assign:rules_alpha {trail}
a      -> b

## Prover.split_alpha_beta#assign:rules_beta {trail}
&(...) -> b

## Prover.process_rule {doc}
process a -> b rule

## Prover.process_rule {lead}
TODO write more?

## Prover.process_rule#try {lead}
this is the core of processing

## Prover._process_rule#param:self {post}
right part first

## Prover._process_rule#if:isinstance(b, And) {lead}
a -> b & c    -->  a -> b  ;  a -> c
(?) FIXME this is only correct when b & c != null !

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(b, Or) {lead}
a -> b | c    -->  !b & !c -> !a
              -->   a & !b -> c
              -->   a & !c -> b

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(b, Or)/if:not isinstance(a, Logic) {lead}
detect tautology first

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(b, Or)/if:not isinstance(a, Logic) {trail}
Atom

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(b, Or)/if:not isinstance(a, Logic)/if:a in b.args {lead}
tautology:  a -> a|c|...

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(a, And) {lead~1}
left part

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(a, And) {lead~2}
a & b -> c    -->  IRREDUCIBLE CASE -- WE STORE IT AS IS
                   (this will be the basis of beta-network)

## Prover._process_rule#if:isinstance(b, And)/elif:isinstance(a, And)/call:self.proved_rules.append/arg:(a, b)/item:a {post}
XXX NOTE at present we ignore  !c -> !a | !b

## Prover._process_rule#if:isinstance(b, And)/else/call:self.proved_rules.append~1 {lead}
both `a` and `b` are atoms

## Prover._process_rule#if:isinstance(b, And)/else/call:self.proved_rules.append~1/arg:(a, b)/item:a {trail}
a  -> b

## Prover._process_rule#if:isinstance(b, And)/else/call:self.proved_rules.append~2/arg:(Not(b), Not(a))/item:Not(b)/arg:b {trail}
!b -> !a

## FactRules {lead}
\#######################################

## FactRules {doc}
Rules that describe how to deduce facts in logic space

       When defined, these rules allow implications to quickly be determined
       for a set of facts. For this precomputed deduction tables are used.
       see `deduce_all_facts`   (forward-chaining)

       Also it is possible to gather prerequisites for a fact, which is tried
       to be proven.    (backward-chaining)


       Definition Syntax
       -----------------

       a -> b       -- a=T -> b=T  (and automatically b=F -> a=F)
       a -> !b      -- a=T -> b=F
       a == b       -- a -> b & b -> a
       a -> b & c   -- a=T -> b=T & c=T
       # TODO b | c


       Internals
       ---------

       .full_implications[k, v]: all the implications of fact k=v
       .beta_triggers[k, v]: beta rules that might be triggered when k=v
       .prereq  -- {} k <- [] of k's prerequisites

       .defined_facts -- set of defined fact names
    

## FactRules.__init__ {doc}
Compile rules into internal lookup tables

## FactRules.__init__#assign:P {lead}
--- parse and process rules ---

## FactRules.__init__#for:rule in rules/assign:a, op, b {lead}
XXX `a` is hardcoded to be always atom

## FactRules.beta_rules {lead}
--- build deduction networks ---

## FactRules.__init__#assign:impl_a {lead}
deduce alpha implications

## FactRules.__init__#assign:impl_ab {lead}
now:
- apply beta rules to alpha chains  (static extension), and
- further associate beta rules to alpha chain (for inference
at runtime)

## FactRules.defined_facts {lead}
extract defined fact names

## FactRules.__init__#assign:full_implications {lead}
build rels (forward chains)

## FactRules.__init__#assign:prereq {lead}
build prereq (backward chains)

## FactKB {doc}

    A simple propositional knowledge base relying on compiled inference rules.
    

## FactKB._tell {doc}
Add fact k=v to the knowledge base.

        Returns True if the KB has actually been updated, False otherwise.
        

## FactKB.deduce_all_facts {lead}
*********************************************
* This is the workhorse, so keep it *fast*. *
*********************************************

## FactKB.deduce_all_facts {doc}

        Update the KB with all the implications of a list of facts.

        Facts can be specified as a dictionary or as a list of (key, value)
        pairs.
        

## FactKB.deduce_all_facts#assign:full_implications {lead}
keep frequently used attributes locally, so we'll avoid extra
attribute access overhead

## FactKB.deduce_all_facts#while:facts/for:k, v in facts {lead}
--- alpha chains ---

## FactKB.deduce_all_facts#while:facts/for:k, v in facts/for:key, value in full_implications[k, v] {lead}
lookup routing tables

## FactKB.deduce_all_facts#while:facts/assign:facts {lead}
--- beta chains ---
