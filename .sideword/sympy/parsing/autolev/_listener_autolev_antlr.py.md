---
style: plain
---

## declare_bodies#call:self.write~3 {lead}
We set a dummy mass and inertia here.
They will be reset using the setters later in the code anyway.

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o" {lead}
Inertia has been defined about center of mass.

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/if:v2 == self.inertia_point[v1] {lead}
Asking point is cm as well

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/if:v2 == self.inertia_point[v1]/else {lead}
Asking point is not cm

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/else {lead}
Inertia has been defined about another point

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/else/if:v2 == self.inertia_point[v1] {lead}
Asking point is the defined point

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/else/if:v2 == self.inertia_point[v1]/elif:v2 == v1 + "o" {lead}
Asking point is cm

## inertia_func#if:self.type2[v1] == "particle"/elif:self.type2[v1] == "bodies"/if:self.inertia_point[v1] == v1 + "o"/else/if:v2 == self.inertia_point[v1]/else {lead}
Asking point is some other point

## processConstants#assign:name {lead}
Process constant declarations of the type: Constants F = 3, g = 9.81

## processConstants#if:"=" in ctx.getText()/call:self.write {lead}
self.inputs.update({self.symbol_table[name]: self.getValue(ctx.getChild(2))})

## processConstants#if:"=" in ctx.getText()/else {lead}
Constants declarations of the type: Constants A, B

## processConstants#if:ctx.getChildCount() == 2 {lead}
Process constant declarations of the type: Constants C+, D-

## processConstants#if:ctx.getChildCount() == 2/if:ctx.getChild(1).getText() == "+" {lead}
This is set for declaring nonpositive=True and nonnegative=True

## processConstants#if:"{" in ctx.getText() {lead}
Process constant declarations of the type: Constants K{4}, a{1:2, 1:2}, b{1:2}

## processVariables#assign:name {lead}
Specified F = x*N1> + y*N2>

## processVariables#if:ctx.getChildCount() == 1 {lead}
Process variables of the type: Variables qA, qB

## processVariables#if:ctx.getChildCount() == 1/elif:"'" in ctx.getText() and "{" not in ctx.getText() {lead}
Process variables of the type: Variables x', y''

## processVariables#if:ctx.getChildCount() == 1/elif:"{" in ctx.getText()/if:"'" in ctx.getText() {lead}
Process variables of the type: Variales x{3}, y{2}

## processVariables#if:ctx.getChildCount() == 1/elif:"{" in ctx.getText()/if:":" in ctx.getText()/if:"," in ctx.getText() {lead}
Variables C{1:2, 1:2}

## processVariables#if:ctx.getChildCount() == 1/elif:"{" in ctx.getText()/if:":" in ctx.getText()/if:"," in ctx.getText()/else {lead}
Variables C{1:2}

## processVariables#if:ctx.getChildCount() == 1/elif:"{" in ctx.getText()/if:":" in ctx.getText()/elif:"," in ctx.getText() {lead}
Variables C{1,3}

## writeVariables#if:self.var_list {lead}
print(self.sign)
print(self.symbol_table)

## MyListener.tree_property {lead}
Stores data in tree nodes(tree annotation). Especially useful for expr reconstruction.

## MyListener.symbol_table {lead}
Stores the declared variables, constants etc as they are declared in Autolev and SymPy
{"<Autolev symbol>": "<SymPy symbol>"}.

## MyListener.symbol_table2 {lead}
Similar to symbol_table. Used for storing Physical entities like Frames, Points,
Particles, Bodies etc

## MyListener.sign {lead}
Used to store nonpositive, nonnegative etc for constants and number of "'"s (order of diff)
in variables.

## MyListener.var_list {lead}
Simple list used as a store to pass around variables between the 'process' and 'write'
methods.

## MyListener.type {lead}
Stores the type of a declared variable (constants, variables, specifieds etc)

## MyListener.type2 {lead}
Similar to self.type. Used for storing the type of Physical entities like Frames, Points,
Particles, Bodies etc

## MyListener.matrix_expr {lead}
These lists are used to distinguish matrix, numeric and vector expressions.

## MyListener.explicit {lead}
Stores the variables and their rhs for substituting upon the Autolev command EXPLICIT.

## MyListener.__init__#call:self.output_code.append~1 {lead}
Write code to import common dependencies.

## MyListener.maxDegree {lead}
Just a store for the max degree variable in a line.

## MyListener.inputs {lead}
Stores the input parameters which are then used for codegen and numerical analysis.

## MyListener.outputs {lead}
Stores the variables which appear in Output Autolev commands.

## MyListener.settings {lead}
Stores the settings specified by the user. Ex: Complex on/off, Degrees on/off

## MyListener.in_inputs {lead}
Boolean which changes the behaviour of some expression reconstruction
when parsing Input Autolev commands.

## MyListener.newtonian {lead}
Stores for the physical entities.

## MyListener.include_numeric {lead}
PyDy ode code will be included only if this flag is set to True.

## MyListener.exitVarDecl#param:self {post}
This event method handles variable declarations. The parse tree node varDecl contains
one or more varDecl2 nodes. Eg varDecl for 'Constants a{1:2, 1:2}, b{1:2}' has two varDecl2
nodes(one for a{1:2, 1:2} and one for b{1:2}).

## MyListener.exitVarDecl#if:self.getValue(ctx.varType()) == "constant" {lead~1}
Variable declarations are processed and stored in the event method exitVarDecl2.
This stored information is used to write the final SymPy output code in the exitVarDecl event method.

## MyListener.exitVarDecl#if:self.getValue(ctx.varType()) == "constant" {lead~2}
determine the type of declaration

## MyListener.exitVarType#assign:name {lead}
Annotate the varType tree node with the type of the variable declaration.

## MyListener.exitVarDecl2#param:self {post}
Variable declarations are processed and stored in the event method exitVarDecl2.
This stored information is used to write the final SymPy output code in the exitVarDecl event method.
This is the case for constants, variables, specifieds etc.

## MyListener.exitVarDecl2#if:self.getValue(ctx.parentCtx.varType()) == "constant" {lead~1}
This isn't the case for all types of declarations though. For instance
Frames A, B, C, N cannot be defined on one line in SymPy. So we do not append A, B, C, N
to a var_list or use exitVarDecl. exitVarDecl2 directly writes out to the file.

## MyListener.exitVarDecl2#if:self.getValue(ctx.parentCtx.varType()) == "constant" {lead~2}
determine the type of declaration

## MyListener.exitVarDecl2 {post}
================== Subrules of parser rule expr (Start) ====================== #

## MyListener.exitId#assign:python_keywords {lead}
Tree annotation for ID which is a labeled subrule of the parser rule expr.
A_C

## MyListener.exitId#if:"_" in ctx.ID().getText() and ctx.ID().getText().count('_') == 1/else/if:ctx.ID().getText().lower() == "pi" {lead}
Reserved constant Pi

## MyListener.exitId#if:"_" in ctx.ID().getText() and ctx.ID().getText().count('_') == 1/else/if:ctx.ID().getText().lower() == "pi"/elif:ctx.ID().getText().lower() == "t" {lead}
Reserved variable T (for time)

## MyListener.exitInt#assign:int_text {lead}
Tree annotation for int which is a labeled subrule of the parser rule expr.

## MyListener.exitFloat#assign:floatText {lead}
Tree annotation for float which is a labeled subrule of the parser rule expr.

## MyListener.exitAddSub#if:ctx.expr(0) in self.matrix_expr or ctx.expr(1) in self.matrix_expr {lead}
Tree annotation for AddSub which is a labeled subrule of the parser rule expr.
The subrule is expr = expr (+|-) expr

## MyListener.exitMulDiv#try {lead}
Tree annotation for MulDiv which is a labeled subrule of the parser rule expr.
The subrule is expr = expr (*|/) expr

## MyListener.exitNegativeOne#call:self.setValue {lead}
Tree annotation for negativeOne which is a labeled subrule of the parser rule expr.

## MyListener.exitParens#if:ctx.expr() in self.matrix_expr {lead}
Tree annotation for parens which is a labeled subrule of the parser rule expr.
The subrule is expr = '(' expr ')'

## MyListener.exitExponent#if:ctx.expr(0) in self.matrix_expr or ctx.expr(1) in self.matrix_expr {lead}
Tree annotation for Exponent which is a labeled subrule of the parser rule expr.
The subrule is expr = expr ^ expr

## MyListener.exitFunction#param:self {post}
Tree annotation for function which is a labeled subrule of the parser rule expr.

## MyListener.exitFunction#assign:ch {lead}
The difference between this and FunctionCall is that this is used for non standalone functions
appearing in expressions and assignments.
Eg:
When we come across a standalone function say Expand(E, n:m) then it is categorized as FunctionCall
which is a parser rule in itself under rule stat. exitFunctionCall() takes care of it and writes to the file.

On the other hand, while we come across E_diff = D(E, y), we annotate the tree node
of the function D(E, y) with the SymPy equivalent in exitFunction().
In this case it is the method exitAssignment() that writes the code to the file and not exitFunction().

## MyListener.exitFunction#if:func_name == "expand" {lead}
Expand(y, n:m) *

## MyListener.exitFunction#if:func_name == "expand"/if:ch.expr(0) in self.matrix_expr or (expr in self.type.keys() and self.type[expr] == "matrix")/call:self.setValue {lead}
_sm.Matrix([i.expand() for i in z]).reshape(z.shape[0], z.shape[1])

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "factor" {lead}
Factor(y, x) *

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "d" {lead}
D(y, x)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "dt" {lead}
Dt(y)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "explicit" {lead}
Explicit(EXPRESS(IMPLICIT>,C))

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "taylor" {lead}
Taylor(y, 0:2, w=a, x=0)
TODO: Currently only works with symbols. Make it work for dynamicsymbols.

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "evaluate" {lead}
Evaluate(y, a=x, b=2)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "polynomial" {lead}
Polynomial([a, b, c], x)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "roots" {lead}
Roots(Poly, x, 2)
Roots([1; 2; 3; 4])

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ("transpose", "inv", "inverse") {lead}
Transpose(A), Inv(A)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "eig" {lead}
Eig(A)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "eig"/call:self.setValue {lead}
"_sm.Matrix([i.evalf() for i in " +

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "diagmat" {lead}
Diagmat(n, m, x)
Diagmat(3, 1)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "diagmat"/if:ch.getChildCount() == 6/elif:ch.getChildCount() == 8/assign:n {lead}
_sm.Matrix([x if i==j else 0 for i in range(n) for j in range(m)]).reshape(n, m)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ("cols", "rows") {lead}
Cols(A)
Cols(A, 1)
Cols(A, 1, 2:4, 3)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ["det", "trace"] {lead}
Det(A) Trace(A)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "element" {lead}
Element(A, 2, 3)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ["max", "min"]/assign:l {lead}
max(x, y, z)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "coef" {lead}
Coef(y, x)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "coef"/if:ch.expr(0) in self.matrix_expr and ch.expr(1) in self.matrix_expr {lead}
A41_A53=COEF([RHS(U4);RHS(U5)],[U1,U2,U3])

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "coef"/if:ch.expr(0) in self.matrix_expr and ch.expr(1) in self.matrix_expr/for:i in range(icount)/for:j in range(jcount)/call:l.append {lead}
a41_a53[i,j] = u4.expand().coeff(u1)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ("exclude", "include") {lead}
Exclude(y, x) Include(y, x)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "rhs" {lead}
RHS(y)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "arrange" {lead}
Arrange(y, n, x) *

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "replace" {lead}
Replace(y, sin(x)=3)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "dot" {lead}
Dot(Loop>, N1>)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "cross" {lead}
Cross(w_A_N>, P_NA_AB>)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "mag" {lead}
Mag(P_O_Q>)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "matrix" {lead}
MATRIX(A, I_R>>)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "vector" {lead}
VECTOR(A, ROWS(EIGVECS,1))

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "express" {lead}
Express(A2>, B)
Here I am dealing with all the Inertia commands as I expect the users to use Inertia
commands only with Express because SymPy needs the Reference frame to be specified unlike Autolev.

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "cm" {lead}
CM(P)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "partials" {lead}
PARTIALS(V_P1_E>,U1)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "unitvec" {lead}
UnitVec(A1>+A2>+A3>)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "units" {lead}
Units(deg, rad)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name == "mass" {lead}
Mass(A)

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ["fr", "frstar"] {lead}
Fr() FrStar()
_me.KanesMethod(n, q_ind, u_ind, kd, velocity_constraints).kanes_equations(pl, fl)[0]

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ["fr", "frstar"]/if:not self.kane_parsed/if:not self.kd_eqs {lead}
Do all of this if kd_eqs are not specified

## MyListener.exitFunction#if:func_name == "expand"/elif:func_name in ["fr", "frstar"]/if:self.dependent_variables~1 {lead}
deal with velocity constraints

## MyListener.exitMatrices#param:self {post}
Tree annotation for Matrices which is a labeled subrule of the parser rule expr.

## MyListener.exitMatrices#call:self.matrix_expr.append {lead~1}
MO = [a, b; c, d]
we generate _sm.Matrix([a, b, c, d]).reshape(2, 2)
The reshape values are determined by counting the "," and ";" in the Autolev matrix

## MyListener.exitMatrices#call:self.matrix_expr.append {lead~2}
Eg:
[1, 2, 3; 4, 5, 6; 7, 8, 9; 10, 11, 12]
semicolon_count = 3 and rows = 3+1 = 4
comma_count = 8 and cols = 8/rows + 1 = 8/4 + 1 = 3

## MyListener.exitMatrices#call:self.matrix_expr.append {lead~3}
TODO** Parse block matrices

## MyListener.exitRegularAssign {lead}
================== Subrules of parser rule expr (End) ====================== #

## MyListener.exitRegularAssign#if:ctx.equals().getText() in ["=", "+=", "-=", "*=", "/="] {lead}
Handle assignments of type ID = expr

## MyListener.exitIndexAssign#if:ctx.equals().getText() in ["=", "+=", "-=", "*=", "/="] {lead}
Handle assignments of type ID[index] = expr

## MyListener.exitIndexAssign#if:ctx.index().getChildCount() == 1 {lead}
Handle assignments of type ID[2] = expr

## MyListener.exitIndexAssign#if:ctx.index().getChildCount() == 1/if:ctx.index().getChild(0).getText() == "1"/else/call:self.write~1 {lead}
m = m.row_insert(m.shape[0], _sm.Matrix([[0]]))

## MyListener.exitIndexAssign#if:ctx.index().getChildCount() == 1/elif:ctx.index().getChildCount() == 3 {lead}
Handle assignments of type ID[2, 2] = expr

## MyListener.exitVecAssign#assign:ch {lead}
Handle assignments of the type vec = expr

## MyListener.exitVecAssign#if:"_" in ch.ID().getText()/if:num == 2/if:v1 == "p"/call:self.write {lead}
ab.set_pos(na, la*a.x)

## MyListener.exitVecAssign#if:"_" in ch.ID().getText()/if:num == 2/if:v1 == "p"/elif:v1 in ("w", "alf")/if:self.type2[v2] == "bodies" {lead}
a.set_ang_vel(n, qad*a.z)

## MyListener.exitInputs2 {lead}
Inputs

## MyListener.exitInputs2#if:ctx.getChildCount() == 3 {lead}
Stores numerical values given by the input command which
are used for codegen and numerical analysis.

## MyListener.exitCodegen {lead}
Code commands

## MyListener.exitCodegen#param:self {post}
Handles the CODE() command ie the solvers and the codgen part.
Uses linsolve for the algebraic solvers and nsolve for non linear solvers.

## MyListener.exitCodegen#if:ctx.functionCall().getChild(0).getText().lower() == "algebraic"/elif:ctx.functionCall().getChild(0).getText().lower() == "nonlinear"/for:i in self.inputs.keys() {lead}
print(self.inputs)

## MyListener.exitCodegen#if:ctx.functionCall().getChild(0).getText().lower() == "algebraic"/elif:ctx.functionCall().getChild(0).getText().lower() in ["ode", "dynamics"] and self.include_numeric/if:self.kane_type == "no_args"/assign:numerical_constants {lead}
numerical constants

## MyListener.exitCodegen#if:ctx.functionCall().getChild(0).getText().lower() == "algebraic"/elif:ctx.functionCall().getChild(0).getText().lower() in ["ode", "dynamics"] and self.include_numeric/if:self.kane_type == "no_args"/assign:t_final {lead}
t = linspace

## MyListener.exitCodegen#if:ctx.functionCall().getChild(0).getText().lower() == "algebraic"/elif:ctx.functionCall().getChild(0).getText().lower() in ["ode", "dynamics"] and self.include_numeric/if:self.kane_type == "no_args"/assign:other_outputs {lead}
For outputs other than qs and us.

## MyListener.exitFunctionCall {lead}
Standalone function calls (used for dual functions)

## MyListener.exitFunctionCall#param:self {post}
Basically deals with standalone function calls ie functions which are not a part of
expressions and assignments. Autolev Dual functions can both appear in standalone
function calls and also on the right hand side as part of expr or assignment.

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat {lead~1}
Dual functions are indicated by a * in the comments below

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat {lead~2}
Checks if the function is a statement on its own

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand" {lead}
Expand(E, n:m) *

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/assign:expr {lead}
If the first argument is a pre declared variable.

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "factor" {lead}
Factor(E, x) *

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "solve" {lead}
Solve(Zero, x, y)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "arrange" {lead}
Arrange(y, n, x) *

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "eig" {lead}
Eig(M, EigenValue, EigenVec)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "eig"/call:self.write~1 {lead}
_sm.Matrix([i.evalf() for i in (i_s_so).eigenvals().keys()])

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "eig"/call:self.write~2 {lead}
_sm.Matrix([i[2][0].evalf() for i in (i_s_o).eigenvects()]).reshape(i_s_o.shape[0], i_s_o.shape[1])

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "simprot" {lead}
Simprot(N, A, 3, qA)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "simprot"/if:self.type2[ctx.expr(0).getText().lower()] == "frame" {lead}
A.orient(N, 'Axis', qA, N.z)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "express" {lead}
Express(A2>, B) *

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "angvel" {lead}
Angvel(A, B)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name in ("v2pts", "a2pts", "v2pt", "a1pt") {lead}
v2pts(N, A, O, P)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "gravity" {lead}
Gravity(g*N1>)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "explicit" {lead}
Explicit(EXPRESS(IMPLICIT>,C))

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name in ("force", "torque") {lead}
Force(O/Q, -k*Stretch*Uvec>)

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "constrain" {lead}
Constrain(Dependent[qB])

## MyListener.exitFunctionCall#if:ctx.parentCtx.getRuleIndex() == AutolevParser.RULE_stat/if:func_name == "expand"/elif:func_name == "kane" {lead}
Kane()

## MyListener.exitSettings {lead}
Settings

## MyListener.exitSettings#try {lead}
Stores settings like Complex on/off, Degrees on/off etc in self.settings.

## MyListener.exitMassDecl2#assign:particle {lead}
Used for declaring the masses of particles and rigidbodies.

## MyListener.exitInertiaDecl#try~2 {lead}
body_a.inertia = (_me.inertia(body_a, I1, I2, I3, 0, 0, 0), body_a_cm)
