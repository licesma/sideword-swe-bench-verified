---
style: plain
---

## Order.__new__#if:variables/if:len(variables) > 1/assign:expr {lead}
XXX: better way?  We need this expand() to
workaround e.g: expr = x*(x + y).
(x*(x + y)).as_leading_term(x, y) currently returns
x*y (wrong order term!).  That's why we want to deal with
expand()'ed expr (handled in "if expr.is_Add" branch below).

## Order.__new__#if:variables/while:old_expr != expr/if:expr.is_Add/elif:expr/try/except:PoleError/if:isinstance(expr, Function) or all(isinstance(arg, Function) for arg in expr.args)/pass {lead}
It is not possible to simplify an expression
containing only functions (which raise error on
call to leading term) further

## Order.__new__#if:variables/while:old_expr != expr/if:expr.is_Add/elif:expr/if:expr.is_zero {lead}
It would probably be better to handle this somewhere
else. This is needed for a testcase in which there is a
symbol with the assumptions zero=True.

## Order.__new__#if:variables/while:old_expr != expr/if:expr.is_Add/elif:expr/if:len(args) == 1/assign:x {lead}
The definition of O(f(x)) symbol explicitly stated that
the argument of f(x) is irrelevant.  That's why we can
combine some power exponents (only "on top" of the
expression tree for f(x)), e.g.:
x**p * (-x)**q -> x**(p+q) for real p, q.

## Order.__new__#assign:vp {lead}
create Order instance:

## Order.contains {doc}

        Return True if expr belongs to Order(self.expr, \*self.variables).
        Return False if self belongs to expr.
        Return None if the inclusion relation cannot be determined
        (e.g. when self and expr have different symbols).
        

## Order.contains#if:expr.is_Order/if:expr.expr == self.expr/return {lead}
O(1) + O(1), O(1) + O(1, x), etc.

## Order._eval_subs#if:old in self.variables/if:new.is_symbol/else/if:len(syms) == 1 or old in syms/assign:point {lead}
First, try to substitute self.point in the "new"
expr to see if this is a fixed point.
E.g.  O(y).subs(y, sin(x))
