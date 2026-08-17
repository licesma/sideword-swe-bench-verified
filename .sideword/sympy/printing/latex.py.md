---
style: plain
---

## <module> {doc}

A Printer which converts an expression into its LaTeX equivalent.


## <module>#import:sympy.printing.precedence~1 {lead}
sympy.printing imports

## accepted_latex_functions {lead}
Hand-picked functions which can be used directly in both LaTeX and MathJax
Complete list at
https://docs.mathjax.org/en/latest/tex.html#supported-latex-commands
This variable only contains those functions which SymPy uses.

## modifier_dict {lead}
Variable name modifiers

## modifier_dict#key:mathring {lead}
Accents

## modifier_dict#key:bold {lead}
Faces

## modifier_dict#key:norm {lead}
Brackets

## _between_two_numbers_p#item:re.compile(r'[0-9][} ]*$')/arg:r'[0-9][} ]*$' {trail}
search

## _between_two_numbers_p#item:re.compile(r'[0-9]')/arg:r'[0-9]' {trail}
match

## latex_escape {doc}

    Escape a string such that latex interprets it as plaintext.

    We cannot use verbatim easily with mathjax, so escaping is easier.
    Rules from https://tex.stackexchange.com/a/34586/41112.
    

## LatexPrinter._add_parens_lspace {lead}
TODO: merge this with the above, which requires a lot of test changes

## LatexPrinter.parenthesize_super {doc}

        Protect superscripts in s

        If the parenthesize_super option is set, protect with parentheses, else
        wrap in braces.
        

## LatexPrinter._needs_brackets {doc}

        Returns True if the expression needs to be wrapped in brackets when
        printed, False otherwise. For example: a + b => True; a => False;
        10 => False; -10 => True.
        

## LatexPrinter._needs_function_brackets {doc}

        Returns True if the expression needs to be wrapped in brackets when
        passed as an argument to a function, False otherwise. This is a more
        liberal version of _needs_brackets, in that many expressions which need
        to be wrapped in brackets when added/subtracted/raised to a power do
        not need them when passed to a function. Such an example is a*b.
        

## LatexPrinter._needs_function_brackets#if:not self._needs_brackets(expr)/else/if:expr.is_Mul and not self._mul_is_clean(expr) {lead}
Muls of the form a*b*c... can be folded

## LatexPrinter._needs_function_brackets#if:not self._needs_brackets(expr)/else/if:expr.is_Mul and not self._mul_is_clean(expr)/elif:expr.is_Pow and not self._pow_is_clean(expr) {lead}
Pows which don't need brackets can be folded

## LatexPrinter._needs_function_brackets#if:not self._needs_brackets(expr)/else/if:expr.is_Mul and not self._mul_is_clean(expr)/elif:expr.is_Add or expr.is_Function {lead}
Add and Function always need brackets

## LatexPrinter._needs_mul_brackets {doc}

        Returns True if the expression needs to be wrapped in brackets when
        printed as part of a Mul, False otherwise. This is True for Add,
        but also for some container objects that would not need brackets
        when appearing last in a Mul, e.g. an Integral. ``last=True``
        specifies that this expr is the last to appear in a Mul.
        ``first=True`` specifies that this expr is the first to appear in
        a Mul.
        

## LatexPrinter._needs_add_brackets {doc}

        Returns True if the expression needs to be wrapped in brackets when
        printed as part of an Add, False otherwise.  This is False for most
        things.
        

## LatexPrinter._print_Float#assign:dps {lead}
Based off of that in StrPrinter

## LatexPrinter._print_Float#assign:separator {lead}
Must always have a mul symbol (as 2.5 10^{20} just looks odd)
thus we use the number separator

## LatexPrinter._print_Mul.convert#if:not expr.is_Mul/else/assign:args {lead}
If quantities are present append them at the back

## LatexPrinter._print_Mul.convert_args#for:i, term in enumerate(args)/if:_between_two_numbers_p[0].search(last_term_tex) and _between_two_numbers_p[1].match(str(term))/assign:_tex {lead}
between two numbers

## LatexPrinter._print_Mul#if:isinstance(expr, Mul) {lead}
Check for unevaluated Mul. In this case we need to make sure the
identities are visible, multiple Rational factors are not combined
etc so we display in a straight-forward form that fully preserves all
args and their order.
XXX: _print_Pow calls this routine with instances of Pow...

## LatexPrinter._print_Mul#if:denom is S.One and Pow(1, -1, evaluate=False) not in expr.args/assign:tex {lead}
use the original expression here, since fraction() may have
altered it when producing numer and denom

## LatexPrinter._print_Mul#if:denom is S.One and Pow(1, -1, evaluate=False) not in expr.args/else/if:self._settings['fold_short_frac'] and ldenom <= 2 and "^" not in sdenom/if:self._needs_mul_brackets(numer, last=False) {lead}
handle short fractions

## LatexPrinter._print_Mul#if:denom is S.One and Pow(1, -1, evaluate=False) not in expr.args/else/if:self._settings['fold_short_frac'] and ldenom <= 2 and "^" not in sdenom/elif:ratio is not None and len(snumer.split()) > ratio*ldenom/if:self._needs_mul_brackets(numer, last=True) {lead}
handle long fractions

## LatexPrinter._print_Mul#if:denom is S.One and Pow(1, -1, evaluate=False) not in expr.args/else/if:self._settings['fold_short_frac'] and ldenom <= 2 and "^" not in sdenom/elif:ratio is not None and len(snumer.split()) > ratio*ldenom/if:self._needs_mul_brackets(numer, last=True)/elif:numer.is_Mul/assign:a {lead}
split a long numerator

## LatexPrinter._print_Pow#if:expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 and self._settings['root_notation'] {lead}
Treat x**Rational(1,n) as special case

## LatexPrinter._print_Pow#if:expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 and self._settings['root_notation']/elif:self._settings['fold_frac_powers'] and expr.exp.is_Rational and expr.exp.q != 1/if:expr.base.is_Symbol {lead}
issue #12886: add parentheses for superscripts raised to powers

## LatexPrinter._print_Pow#if:expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 and self._settings['root_notation']/elif:expr.exp.is_Rational and expr.exp.is_negative and expr.base.is_commutative/if:expr.base == 1 {lead}
special case for 1^(-x), issue 9216

## LatexPrinter._print_Pow#if:expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 and self._settings['root_notation']/elif:expr.exp.is_Rational and expr.exp.is_negative and expr.base.is_commutative/if:expr.base.is_Rational and expr.base.p*expr.base.q == abs(expr.base.q) {lead}
special case for (1/x)^(-y) and (-1/-x)^(-y), issue 20252

## LatexPrinter._print_Pow#if:expr.exp.is_Rational and abs(expr.exp.p) == 1 and expr.exp.q != 1 and self._settings['root_notation']/elif:expr.exp.is_Rational and expr.exp.is_negative and expr.base.is_commutative/return {lead}
things like 1/x

## LatexPrinter._helper_print_standard_power#assign:base {lead}
issue #12886: add parentheses around superscripts raised
to powers

## LatexPrinter._helper_print_standard_power#if:expr.base.is_Symbol/elif:isinstance(expr.base, Derivative) and base.startswith(r'\left(') and re.match(r'\\left\(\\d?d?dot', base) and base.endswith(r'\right)')/assign:base {lead}
don't use parentheses around dotted derivative

## LatexPrinter._helper_print_standard_power#if:expr.base.is_Symbol/elif:isinstance(expr.base, Derivative) and base.startswith(r'\left(') and re.match(r'\\left\(\\d?d?dot', base) and base.endswith(r'\right)')/assign:base {trail}
remove outermost added parens

## LatexPrinter._print_Integral#if:len(expr.limits) <= 4 and all(len(lim) == 1 for lim in expr.limits) {lead}
Only up to \iiiint exists

## LatexPrinter._print_Integral#if:len(expr.limits) <= 4 and all(len(lim) == 1 for lim in expr.limits)/assign:tex {lead}
Use len(expr.limits)-1 so that syntax highlighters don't think
\" is an escaped quote

## LatexPrinter._hprint_Function {doc}

        Logic to decide how to render a function to latex
          - if it is a recognized latex name, use the appropriate latex command
          - if it is a single letter, just use that letter
          - if it is a longer name, then put \operatorname{} around it and be
            mindful of undercores in the name
        

## LatexPrinter._print_Function {doc}

        Render functions to LaTeX, handling functions that LaTeX knows about
        e.g., sin, cos, ... by using the proper LaTeX command (\sin, \cos, ...).
        For single-letter function names, render them as regular LaTeX math
        symbols. For multi-letter function names that LaTeX does not know
        about, (e.g., Li, sech) use \operatorname{} so that the function name
        is rendered in Roman font and LaTeX handles spacing properly.

        expr is the expression involving the function
        exp is an exponent
        

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/assign:inv_trig_style {lead}
How inverse trig functions should be displayed, formats are:
abbreviated: asin, full: arcsin, power: sin^-1

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/assign:inv_trig_power_case {lead}
If we are dealing with a power-style inverse trig function

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/assign:can_fold_brackets {lead}
If it is applicable to fold the argument brackets

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/if:func in inv_trig_table {lead}
If the function is an inverse trig function, handle the style

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/if:func in inv_trig_table/if:inv_trig_style == "abbreviated"/elif:inv_trig_style == "power"/if:exp is not None {lead}
Can never fold brackets if we're raised to a power

## LatexPrinter._print_Function#if:hasattr(self, '_print_' + func) and not isinstance(expr, AppliedUndef)/else/if:can_fold_brackets/if:func in accepted_latex_functions/assign:name {lead}
Wrap argument safely to avoid parse-time conflicts
with the function name itself

## LatexPrinter._print_ExpBase#assign:tex {lead}
TODO should exp_polar be printed differently?
     what about exp_polar(0), exp_polar(1)?

## LatexPrinter._deal_with_super_sub#if:style == 'bold' {lead}
apply the style only to the name

## LatexPrinter._deal_with_super_sub#if:supers {lead}
glue all items together:

## LatexPrinter._print_MatrixBase#for:line in range(expr.rows) {trail}
horrible, should be 'rows'

## LatexPrinter._print_TensMul#assign:sign, args {lead}
prints expressions like "A(a)", "3*A(a)", "(1+x)*A(a)"

## LatexPrinter._print_tuple#if:len(expr) == 1/return {lead}
1-tuple needs a trailing separator

## LatexPrinter._print_Range._print_symbolic_range#if:s.args[0] == 0 {lead}
Symbolic Range that cannot be resolved

## LatexPrinter._print_DMP#try/if:p.ring is not None/return {lead}
TODO incorporate order

## LatexPrinter._print_CompositeMorphism#assign:component_names_list {lead}
All components of the morphism have names and it is thus
possible to build the name of the composite.

## LatexPrinter._print_Diagram#if:not diagram.premises/return {lead}
This is an empty diagram.

## LatexPrinter._print_FreeModuleElement#return {lead}
Print as row vector for convenience, for now.

## LatexPrinter._print_Quaternion#assign:s {lead}
TODO: This expression is potentially confusing,
shall we print it as `Quaternion( ... )`?

## LatexPrinter._print_QuotientRing#return {lead}
TODO nicer fractions for few generators...

## LatexPrinter._print_QuotientModule#return {lead}
TODO nicer fractions for few generators...

## LatexPrinter._print_Tr#assign:contents {lead}
TODO: Handle indices

## LatexPrinter.emptyPrinter#assign:s {lead}
default to just printing as monospace, like would normally be shown

## translate#assign:tex {lead}
Process the rest

## translate#if:tex/else/for:key in sorted(modifier_dict.keys(), key=len, reverse=True) {lead}
Process modifiers, if any, and recurse

## print_latex {doc}
Prints LaTeX representation of the given expression. Takes the same
    settings as ``latex()``.

## multiline_latex#assign:l {lead}
Based on code from https://github.com/sympy/sympy/issues/3001

## multiline_latex#for:i in range(n_terms)/if:term_count == terms_per_line/if:i < n_terms-1 {lead}
End of line

## multiline_latex#for:i in range(n_terms)/if:term_count == terms_per_line/if:i < n_terms-1/assign:term_end {lead}
There are terms remaining

## multiline_latex#for:i in range(n_terms)/if:i == 0 {trail}
beginning
