---
style: plain
---

## CosetTable {lead}
\##############################################################################
                          COSET TABLE                                       #
\##############################################################################

## CosetTable.coset_table_max_limit {lead~1}
coset_table: Mathematically a coset table
              represented using a list of lists
alpha: Mathematically a coset (precisely, a live coset)
      represented by an integer between i with 1 <= i <= n
      alpha in c
x: Mathematically an element of "A" (set of generators and
  their inverses), represented using "FpGroupElement"
fp_grp: Finitely Presented Group with < X|R > as presentation.
H: subgroup of fp_grp.
NOTE: We start with H as being only a list of words in generators
      of "fp_grp". Since `.subgroup` method has not been implemented.

## CosetTable {doc}


    Properties
    ==========

    [1] `0 \in \Omega` and `\tau(1) = \epsilon`
    [2] `\alpha^x = \beta \Leftrightarrow \beta^{x^{-1}} = \alpha`
    [3] If `\alpha^x = \beta`, then `H \tau(\alpha)x = H \tau(\beta)`
    [4] `\forall \alpha \in \Omega, 1^{\tau(\alpha)} = \alpha`

    References
    ==========

    .. [1] Holt, D., Eick, B., O'Brien, E.
           "Handbook of Computational Group Theory"

    .. [2] John J. Cannon; Lucien A. Dimino; George Havas; Jane M. Watson
           Mathematics of Computation, Vol. 27, No. 123. (Jul., 1973), pp. 463-490.
           "Implementation and Analysis of the Todd-Coxeter Algorithm"

    

## CosetTable.coset_table_max_limit {lead~2}
default limit for the number of cosets allowed in a
coset enumeration.

## CosetTable.coset_table_limit {lead}
limit for the current instance

## CosetTable.max_stack_size {lead}
maximum size of deduction stack above or equal to
which it is emptied

## CosetTable.p {lead}
"p" is setup independent of Omega and n

## CosetTable.A {lead}
a list of the form `[gen_1, gen_1^{-1}, ... , gen_k, gen_k^{-1}]`

## CosetTable.P {lead}
P[alpha, x] Only defined when alpha^x is defined.

## CosetTable.table {lead}
the mathematical coset table which is a list of lists

## CosetTable.deduction_stack {lead}
used in the coset-table based method of coset enumeration. Each of
the element is called a "deduction" which is the form (alpha, x) whenever
a value is assigned to alpha^x during a definition or "deduction process"

## CosetTable.__init__#assign:H {lead}
Attributes for modified methods.

## CosetTable.omega {doc}
Set of live cosets. 

## CosetTable.copy {doc}

        Return a shallow copy of Coset Table instance ``self``.

        

## CosetTable.n {doc}
The number `n` represents the length of the sublist containing the
        live cosets.

        

## CosetTable.is_complete {lead}
Pg. 152 [1]

## CosetTable.is_complete {doc}

        The coset table is called complete if it has no undefined entries
        on the live cosets; that is, `\alpha^x` is defined for all
        `\alpha \in \Omega` and `x \in A`.

        

## CosetTable.define {lead}
Pg. 153 [1]

## CosetTable.define {doc}

        This routine is used in the relator-based strategy of Todd-Coxeter
        algorithm if some `\alpha^x` is undefined. We check whether there is
        space available for defining a new coset. If there is enough space
        then we remedy this by adjoining a new coset `\beta` to `\Omega`
        (i.e to set of live cosets) and put that equal to `\alpha^x`, then
        make an assignment satisfying Property[1]. If there is not enough space
        then we halt the Coset Table creation. The maximum amount of space that
        can be used by Coset Table can be manipulated using the class variable
        ``CosetTable.coset_table_max_limit``.

        See Also
        ========

        define_c

        

## CosetTable.define#if:len_table >= self.coset_table_limit/raise:ValueError {lead}
abort the further generation of cosets

## CosetTable.define#assign:beta {lead}
beta is the new coset generated

## CosetTable.define#if:modified {lead}
P[alpha][x] = epsilon, P[beta][x**-1] = epsilon

## CosetTable.define_c {doc}

        A variation of ``define`` routine, described on Pg. 165 [1], used in
        the coset table-based strategy of Todd-Coxeter algorithm. It differs
        from ``define`` routine in that for each definition it also adds the
        tuple `(\alpha, x)` to the deduction stack.

        See Also
        ========

        define

        

## CosetTable.define_c#if:len_table >= self.coset_table_limit/raise:ValueError {lead}
abort the further generation of cosets

## CosetTable.define_c#assign:beta {lead}
beta is the new coset generated

## CosetTable.define_c#call:self.deduction_stack.append {lead}
append to deduction stack

## CosetTable.scan_c {doc}

        A variation of ``scan`` routine, described on pg. 165 of [1], which
        puts at tuple, whenever a deduction occurs, to deduction stack.

        See Also
        ========

        scan, scan_check, scan_and_fill, scan_and_fill_c

        

## CosetTable.scan_c#assign:A_dict {lead}
alpha is an integer representing a "coset"
since scanning can be in two cases
1. for alpha=0 and w in Y (i.e generating set of H)
2. alpha in Omega (set of live cosets), w in R (relators)

## CosetTable.scan_c#while:i <= j and table[f][A_dict[word[i]]] is not None {lead}
list of union of generators and their inverses

## CosetTable.scan_c#if:j < i/call:self.coincidence_c {lead}
we have an incorrect completed scan with coincidence f ~ b
run the "coincidence" routine

## CosetTable.scan_c#if:j < i/elif:j == i/assign:table[f][A_dict[word[i]]] {lead}
deduction process

## CosetTable.scan_c#if:j < i/elif:j == i {post}
otherwise scan is incomplete and yields no information

## CosetTable.coincidence_c {lead}
alpha, beta coincide, i.e. alpha, beta represent the pair of cosets where
coincidence occurs

## CosetTable.coincidence_c {doc}

        A variation of ``coincidence`` routine used in the coset-table based
        method of coset enumeration. The only difference being on addition of
        a new coset in coset table(i.e new coset introduction), then it is
        appended to ``deduction_stack``.

        See Also
        ========

        coincidence

        

## CosetTable.coincidence_c#assign:q {lead}
behaves as a queue

## CosetTable.coincidence_c#while:len(q) > 0/for:x in A_dict/if:delta is not None/call:self.deduction_stack.append {lead}
only line of difference from ``coincidence`` routine

## CosetTable.scan {doc}

        ``scan`` performs a scanning process on the input ``word``.
        It first locates the largest prefix ``s`` of ``word`` for which
        `\alpha^s` is defined (i.e is not ``None``), ``s`` may be empty. Let
        ``word=sv``, let ``t`` be the longest suffix of ``v`` for which
        `\alpha^{t^{-1}}` is defined, and let ``v=ut``. Then three
        possibilities are there:

        1. If ``t=v``, then we say that the scan completes, and if, in addition
        `\alpha^s = \alpha^{t^{-1}}`, then we say that the scan completes
        correctly.

        2. It can also happen that scan does not complete, but `|u|=1`; that
        is, the word ``u`` consists of a single generator `x \in A`. In that
        case, if `\alpha^s = \beta` and `\alpha^{t^{-1}} = \gamma`, then we can
        set `\beta^x = \gamma` and `\gamma^{x^{-1}} = \beta`. These assignments
        are known as deductions and enable the scan to complete correctly.

        3. See ``coicidence`` routine for explanation of third condition.

        Notes
        =====

        The code for the procedure of scanning `\alpha \in \Omega`
        under `w \in A*` is defined on pg. 155 [1]

        See Also
        ========

        scan_c, scan_check, scan_and_fill, scan_and_fill_c

        Scan and Fill
        =============

        Performed when the default argument fill=True.

        Modified Scan
        =============

        Performed when the default argument modified=True

        

## CosetTable.scan#assign:A_dict {lead}
alpha is an integer representing a "coset"
since scanning can be in two cases
1. for alpha=0 and w in Y (i.e generating set of H)
2. alpha in Omega (set of live cosets), w in R (relators)

## CosetTable.scan#while:fill or flag == 0/if:j < i/if:modified {lead}
we have an incorrect completed scan with coincidence f ~ b
run the "coincidence" routine

## CosetTable.scan#while:fill or flag == 0/if:j < i/elif:j == i/assign:table[f][A_dict[word[i]]] {lead}
deduction process

## CosetTable.scan#while:fill or flag == 0/if:j < i/elif:fill {post}
otherwise scan is incomplete and yields no information

## CosetTable.scan_check {lead}
used in the low-index subgroups algorithm

## CosetTable.scan_check {doc}

        Another version of ``scan`` routine, described on, it checks whether
        `\alpha` scans correctly under `word`, it is a straightforward
        modification of ``scan``. ``scan_check`` returns ``False`` (rather than
        calling ``coincidence``) if the scan completes incorrectly; otherwise
        it returns ``True``.

        See Also
        ========

        scan, scan_c, scan_and_fill, scan_and_fill_c

        

## CosetTable.scan_check#assign:A_dict {lead}
alpha is an integer representing a "coset"
since scanning can be in two cases
1. for alpha=0 and w in Y (i.e generating set of H)
2. alpha in Omega (set of live cosets), w in R (relators)

## CosetTable.scan_check#if:j < i/return {lead}
we have an incorrect completed scan with coincidence f ~ b
return False, instead of calling coincidence routine

## CosetTable.scan_check#if:j < i/elif:j == i/assign:table[f][A_dict[word[i]]] {lead}
deduction process

## CosetTable.merge {doc}

        Merge two classes with representatives ``k`` and ``lamda``, described
        on Pg. 157 [1] (for pseudocode), start by putting ``p[k] = lamda``.
        It is more efficient to choose the new representative from the larger
        of the two classes being merged, i.e larger among ``k`` and ``lamda``.
        procedure ``merge`` performs the merging operation, adds the deleted
        class representative to the queue ``q``.

        Parameters
        ==========

        'k', 'lamda' being the two class representatives to be merged.

        Notes
        =====

        Pg. 86-87 [1] contains a description of this method.

        See Also
        ========

        coincidence, rep

        

## CosetTable.rep {doc}

        Parameters
        ==========

        `k \in [0 \ldots n-1]`, as for ``self`` only array ``p`` is used

        Returns
        =======

        Representative of the class containing ``k``.

        Returns the representative of `\sim` class containing ``k``, it also
        makes some modification to array ``p`` of ``self`` to ease further
        computations, described on Pg. 157 [1].

        The information on classes under `\sim` is stored in array `p` of
        ``self`` argument, which will always satisfy the property:

        `p[\alpha] \sim \alpha` and `p[\alpha]=\alpha \iff \alpha=rep(\alpha)`
        `\forall \in [0 \ldots n-1]`.

        So, for `\alpha \in [0 \ldots n-1]`, we find `rep(self, \alpha)` by
        continually replacing `\alpha` by `p[\alpha]` until it becomes
        constant (i.e satisfies `p[\alpha] = \alpha`):w

        To increase the efficiency of later ``rep`` calculations, whenever we
        find `rep(self, \alpha)=\beta`, we set
        `p[\gamma] = \beta \forall \gamma \in p-chain` from `\alpha` to `\beta`

        Notes
        =====

        ``rep`` routine is also described on Pg. 85-87 [1] in Atkinson's
        algorithm, this results from the fact that ``coincidence`` routine
        introduces functionality similar to that introduced by the
        ``minimal_block`` routine on Pg. 85-87 [1].

        See Also
        ========

        coincidence, merge

        

## CosetTable.coincidence {lead}
alpha, beta coincide, i.e. alpha, beta represent the pair of cosets
where coincidence occurs

## CosetTable.coincidence {doc}

        The third situation described in ``scan`` routine is handled by this
        routine, described on Pg. 156-161 [1].

        The unfortunate situation when the scan completes but not correctly,
        then ``coincidence`` routine is run. i.e when for some `i` with
        `1 \le i \le r+1`, we have `w=st` with `s = x_1 x_2 \dots x_{i-1}`,
        `t = x_i x_{i+1} \dots x_r`, and `\beta = \alpha^s` and
        `\gamma = \alpha^{t-1}` are defined but unequal. This means that
        `\beta` and `\gamma` represent the same coset of `H` in `G`. Described
        on Pg. 156 [1]. ``rep``

        See Also
        ========

        scan

        

## CosetTable.coincidence#assign:q {lead}
behaves as a queue

## CosetTable.scan_and_fill {lead}
method used in the HLT strategy

## CosetTable.scan_and_fill {doc}

        A modified version of ``scan`` routine used in the relator-based
        method of coset enumeration, described on pg. 162-163 [1], which
        follows the idea that whenever the procedure is called and the scan
        is incomplete then it makes new definitions to enable the scan to
        complete; i.e it fills in the gaps in the scan of the relator or
        subgroup generator.

        

## CosetTable.scan_and_fill_c {doc}

        A modified version of ``scan`` routine, described on Pg. 165 second
        para. [1], with modification similar to that of ``scan_anf_fill`` the
        only difference being it calls the coincidence procedure used in the
        coset-table based method i.e. the routine ``coincidence_c`` is used.

        See Also
        ========

        scan, scan_and_fill

        

## CosetTable.scan_and_fill_c#while:True {lead}
loop until it has filled the alpha row in the table.

## CosetTable.scan_and_fill_c#while:True/while:i <= j and table[f][A_dict[word[i]]] is not None {lead}
do the forward scanning

## CosetTable.scan_and_fill_c#while:True/while:j >= i and table[b][A_dict_inv[word[j]]] is not None {lead}
forward scan was incomplete, scan backwards

## CosetTable.look_ahead {lead}
method used in the HLT strategy

## CosetTable.look_ahead {doc}

        When combined with the HLT method this is known as HLT+Lookahead
        method of coset enumeration, described on pg. 164 [1]. Whenever
        ``define`` aborts due to lack of space available this procedure is
        executed. This routine helps in recovering space resulting from
        "coincidence" of cosets.

        

## CosetTable.look_ahead#for:beta in self.omega {lead}
complete scan all relators under all cosets(obviously live)
without making new definitions

## CosetTable.process_deductions {lead}
Pg. 166

## CosetTable.process_deductions {doc}

        Processes the deductions that have been pushed onto ``deduction_stack``,
        described on Pg. 166 [1] and is used in coset-table based enumeration.

        See Also
        ========

        deduction_stack

        

## CosetTable.process_deductions_check {doc}

        A variation of ``process_deductions``, this calls ``scan_check``
        wherever ``process_deductions`` calls ``scan``, described on Pg. [1].

        See Also
        ========

        process_deductions

        

## CosetTable.switch {doc}
Switch the elements `\beta, \gamma \in \Omega` of ``self``, used
        by the ``standardize`` procedure, described on Pg. 167 [1].

        See Also
        ========

        standardize

        

## CosetTable.compress {lead}
Compression of a Coset Table

## CosetTable.compress {doc}
Removes the non-live cosets from the coset table, described on
        pg. 167 [1].

        

## CosetTable.compress#for:alpha in self.omega/if:gamma != alpha/for:x in A {lead}
replace alpha by gamma in coset table

## CosetTable.compress#assign:self.p {lead}
all the cosets in the table are live cosets

## CosetTable.compress#del:table[len(self.p):] {lead}
delete the useless columns

## CosetTable.compress#for:row in table {lead}
re-define values

## CosetTable.modified_define {lead}
\#############################
     Modified Methods      #
\#############################

## CosetTable.modified_define {doc}

        Define a function p_p from from [1..n] to A* as
        an additional component of the modified coset table.

        Parameters
        ==========

        \alpha \in \Omega
        x \in A*

        See Also
        ========

        define

        

## CosetTable.modified_scan {doc}

        Parameters
        ==========
        \alpha \in \Omega
        w \in A*
        y \in (YUY^-1)
        fill -- `modified_scan_and_fill` when set to True.

        See Also
        ========

        scan
        

## CosetTable.modified_merge {doc}

        Parameters
        ==========

        'k', 'lamda' -- the two class representatives to be merged.
        q -- queue of length l of elements to be deleted from `\Omega` *.
        w -- Word in (YUY^-1)

        See Also
        ========

        merge
        

## CosetTable.modified_rep {doc}

        Parameters
        ==========

        `k \in [0 \ldots n-1]`

        See Also
        ========

        rep
        

## CosetTable.modified_coincidence {doc}

        Parameters
        ==========

        A coincident pair `\alpha, \beta \in \Omega, w \in Y \cup Y^{-1}`

        See Also
        ========

        coincidence

        

## coset_enumeration_r {lead~1}
\##############################################################################
                          COSET ENUMERATION                                 #
\##############################################################################

## coset_enumeration_r {lead~2}
relator-based method

## coset_enumeration_r#assign:C {lead}
1. Initialize a coset table C for < X|R >

## coset_enumeration_r#if:modified {lead}
Define coset table methods.

## coset_enumeration_r#while:alpha < C.n/if:p[alpha] == alpha/try/for:w in R/if:p[alpha] < alpha {lead}
if alpha was eliminated during the scan then break

## coset_enumeration_c {lead}
Pg. 166
coset-table based method

## coset_enumeration_c#assign:X {lead}
Initialize a coset table C for < X|R >

## coset_enumeration_c#assign:R_cyc_red {lead}
replace all the elements by cyclic reductions

## coset_enumeration_c#assign:R_c_list {lead}
a list of subsets of R_c whose words start with "x".
