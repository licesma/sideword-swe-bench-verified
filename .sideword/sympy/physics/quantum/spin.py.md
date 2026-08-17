---
style: plain
---

## <module> {doc}
Quantum mechanical angular momemtum.

## SpinOpBase {lead}
-----------------------------------------------------------------------------
Spin Operators
-----------------------------------------------------------------------------

## SpinOpBase {doc}
Base class for spin operators.

## SpinOpBase._eval_hilbert_space#return {lead}
We consider all j values so our space is infinite.

## SpinOpBase._apply_op#if:isinstance(state, State) {lead}
If the state has only one term

## SpinOpBase._apply_op#if:isinstance(state, State)/elif:isinstance(state, Sum) {lead}
state is a linear combination of states

## SpinOpBase._apply_operator_TensorProduct#if:not (isinstance(self, JxOp) or isinstance(self, JyOp) or isinstance(self, JzOp)) {lead}
Uncoupling operator is only easily found for coordinate basis spin operators
TODO: add methods for uncoupling operators

## SpinOpBase._apply_operator_Sum {lead}
TODO: move this to qapply_Mul

## SpinOpBase._eval_trace#param:self {post}
TODO: use options to use different j values
For now eval at default basis

## SpinOpBase._eval_trace#return {lead}
is it efficient to represent each time
to do a trace?

## JplusOp {doc}
The J+ operator.

## JminusOp {doc}
The J- operator.

## JxOp {doc}
The Jx operator.

## JyOp {doc}
The Jy operator.

## JzOp {doc}
The Jz operator.

## J2Op {doc}
The J^2 operator.

## Rotation._eval_hilbert_space#return {lead}
We consider all j values so our space is infinite.

## Rotation._represent_base#assign:evaluate {lead}
TODO: move evaluation up to represent function/implement elsewhere

## WignerD._eval_wignerd#if:beta == pi/2/for:k in range(2*j + 1) {lead}
Varshalovich Equation (5), Section 4.16, page 113, setting
alpha=gamma=0.

## WignerD._eval_wignerd#if:beta == pi/2/else/assign:size, mvals {lead}
Varshalovich Equation(5), Section 4.7.2, page 87, where we set
beta1=beta2=pi/2, and we get alpha=gamma=pi/2 and beta=phi+pi,
then we use the Eq. (1), Section 4.4. page 79, to simplify:
d(j, m, mp, beta+pi) = (-1)**(j-mp) * d(j, m, -mp, beta)
This happens to be almost the same as in Eq.(10), Section 4.16,
except that we need to substitute -mp for mp.

## WignerD._eval_wignerd#if:beta == pi/2/else/assign:r~1 {lead}
Empirical normalization factor so results match Varshalovich
Tables 4.3-4.12
Note that this exact normalization does not follow from the
above equations

## WignerD._eval_wignerd#if:beta == pi/2/else/assign:r~2 {lead}
Finally, simplify the whole expression

## SpinState {lead}
-----------------------------------------------------------------------------
Spin States
-----------------------------------------------------------------------------

## SpinState {doc}
Base class for angular momentum states.

## SpinState._represent_base#for:p, mval in enumerate(mvals) {lead}
TODO: Use KroneckerDelta if all Euler angles == 0
breaks finding angles on L930

## SpinState._rewrite_basis#if:j.is_number/else/while:self.subs(mi, 0) != self {lead}
make sure not to introduce a symbol already in the state

## SpinState._rewrite_basis#if:j.is_number/else/if:isinstance(self, CoupledSpinState) {lead}
TODO: better way to get angles of rotation

## SpinState._eval_trace#return {lead~1}
One way to implement this method is to assume the basis set k is
passed.
Then we can apply the discrete form of Trace formula here
Tr(|i><j| ) = \Sum_k <k|i><j|k>
then we do qapply() on each each inner product and sum over them.

## SpinState._eval_trace#return {lead~2}
OR

## SpinState._eval_trace#return {lead~3}
Inner product of |i><j| = Trace(Outer Product).
we could just use this unless there are cases when this is not true

## JxKet {doc}
Eigenket of Jx.

    See JzKet for the usage of spin eigenstates.

    See Also
    ========

    JzKet: Usage of spin states

    

## JxBra {doc}
Eigenbra of Jx.

    See JzKet for the usage of spin eigenstates.

    See Also
    ========

    JzKet: Usage of spin states

    

## JyKet {doc}
Eigenket of Jy.

    See JzKet for the usage of spin eigenstates.

    See Also
    ========

    JzKet: Usage of spin states

    

## JyBra {doc}
Eigenbra of Jy.

    See JzKet for the usage of spin eigenstates.

    See Also
    ========

    JzKet: Usage of spin states

    

## JzBra {doc}
Eigenbra of Jz.

    See the JzKet for the usage of spin eigenstates.

    See Also
    ========

    JzKet: Usage of spin states

    

## _build_coupled {lead}
Method used primarily to create coupled_n and coupled_jn by __new__ in
CoupledSpinState
This same method is also used by the uncouple method, and is separated from
the CoupledSpinState class to maintain consistency in defining coupling

## CoupledSpinState {doc}
Base class for coupled angular momentum states.

## CoupledSpinState.__new__#call:SpinState {lead}
Check j and m values using SpinState

## CoupledSpinState.__new__#if:len(jcoupling) == 0 {lead}
Build and check coupling scheme from arguments

## CoupledSpinState.__new__#if:len(jcoupling) == 0/assign:jcoupling {lead}
Use default coupling scheme

## CoupledSpinState.__new__#if:len(jcoupling) == 0/elif:len(jcoupling) == 1/assign:jcoupling {lead}
Use specified coupling scheme

## CoupledSpinState.__new__#if:not (isinstance(jn, list) or isinstance(jn, tuple) or isinstance(jn, Tuple)) {lead}
Check arguments have correct form

## CoupledSpinState.__new__#assign:j {lead}
Build sympified args

## CoupledSpinState.__new__#if:any(2*ji != int(2*ji) for ji in jn if ji.is_number) {lead}
Check values in coupling scheme give physical state

## CoupledSpinState.__new__#return {lead}
Return state

## CoupledSpinState._eval_hilbert_space#if:j.is_number/else/return {lead}
TODO: Need hilbert space fix, see issue 5732
Desired behavior:
ji = symbols('ji')
ret = Sum(ComplexSpace(2*ji + 1), (ji, 0, j))
Temporary fix:

## JxKetCoupled {doc}
Coupled eigenket of Jx.

    See JzKetCoupled for the usage of coupled spin eigenstates.

    See Also
    ========

    JzKetCoupled: Usage of coupled spin states

    

## JxBraCoupled {doc}
Coupled eigenbra of Jx.

    See JzKetCoupled for the usage of coupled spin eigenstates.

    See Also
    ========

    JzKetCoupled: Usage of coupled spin states

    

## JyKetCoupled {doc}
Coupled eigenket of Jy.

    See JzKetCoupled for the usage of coupled spin eigenstates.

    See Also
    ========

    JzKetCoupled: Usage of coupled spin states

    

## JyBraCoupled {doc}
Coupled eigenbra of Jy.

    See JzKetCoupled for the usage of coupled spin eigenstates.

    See Also
    ========

    JzKetCoupled: Usage of coupled spin states

    

## JzBraCoupled {doc}
Coupled eigenbra of Jz.

    See the JzKetCoupled for the usage of coupled spin eigenstates.

    See Also
    ========

    JzKetCoupled: Usage of coupled spin states

    

## couple {lead}
-----------------------------------------------------------------------------
Coupling/uncoupling
-----------------------------------------------------------------------------

## couple#for:tp in a/if:not all([ isinstance(state, SpinState) for state in tp.args]) {lead}
Allow other tensor products to be in expression

## couple#for:tp in a/if:not all([state.__class__ is tp.args[0].__class__ for state in tp.args]) {lead}
If tensor product has all spin states, raise error for invalid tensor product state

## _couple#if:jcoupling_list is None {lead}
Define default coupling if none is specified

## _couple#if:not len(jcoupling_list) == len(states) - 1 {lead}
Check jcoupling_list valid

## _couple#assign:jn {lead}
j values of states to be coupled together

## _couple#assign:coupling_list {lead}
Create coupling_list, which defines all the couplings between all
the spaces from jcoupling_list

## _couple#for:j_coupling in jcoupling_list/assign:n1, n2 {lead}
Least n for all j_n which is coupled as first and second spaces

## _couple#for:j_coupling in jcoupling_list/assign:j1_n {lead}
List of all n's coupled in first and second spaces

## _couple#for:j_coupling in jcoupling_list/assign:n_list[ min(n1, n2) - 1 ] {lead}
Set new j_n to be coupling of all j_n in both first and second spaces

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/assign:diff_max {lead}
Numerical coupling
Iterate over difference between maximum possible j value of each coupling and the actual value

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/for:diff in range(diff_max[-1] + 1)/assign:n {lead}
Determine available configurations

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/for:diff in range(diff_max[-1] + 1)/for:config_num in range(tot)/if:any( [ d > m for d, m in zip(diff_list, diff_max) ] ) {lead}
Skip the configuration if non-physical
This is a lazy check for physical states given the loose restrictions of diff_max

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/for:diff in range(diff_max[-1] + 1)/for:config_num in range(tot)/assign:cg_terms {lead}
Determine term

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/for:diff in range(diff_max[-1] + 1)/for:config_num in range(tot)/if:any([ abs(term[5]) > term[4] for term in cg_terms ]) {lead}
Better checks that state is physical

## _couple#if:all(state.j.is_number and state.m.is_number for state in states)/else/assign:cg_terms {lead}
Symbolic coupling

## _uncouple#if:isinstance(state, CoupledSpinState)/elif:isinstance(state, SpinState)/if:jcoupling_list is None/assign:jcoupling_list {lead}
Use default

## _uncouple#for:j3, (n1, n2) in zip(coupled_jn, coupled_n) {lead}
Create coupling, which defines all the couplings between all the spaces

## _uncouple#for:j3, (n1, n2) in zip(coupled_jn, coupled_n)/assign:j1 {lead}
j's which are coupled as first and second spaces

## _uncouple#for:j3, (n1, n2) in zip(coupled_jn, coupled_n)/call:coupling_list.append {lead}
Build coupling list

## _uncouple#for:j3, (n1, n2) in zip(coupled_jn, coupled_n)/assign:j_list[min(n1 + n2) - 1] {lead}
Set new value in j_list

## _uncouple#if:j.is_number and m.is_number/else/assign:m_str {lead}
Symbolic coupling

## _confignum_to_difflist#assign:diff_list {lead}
Determines configuration of diffs into list_len number of slots

## _confignum_to_difflist#for:n in range(list_len)/assign:rem_spots {lead}
Number of spots after current one

## _confignum_to_difflist#for:n in range(list_len)/assign:rem_configs {lead}
Number of configurations of distributing diff among the remaining spots
