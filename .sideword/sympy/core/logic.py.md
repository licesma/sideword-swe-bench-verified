---
style: plain
---

## <module> {doc}
Logic expressions handling

NOTE
----

at present this is mainly needed for facts.py, feel free however to improve
this stuff for general purpose.


## FuzzyBool {lead}
Type of a fuzzy bool

## fuzzy_and#for:ai in args/if:rv {trail}
this will stop updating if a None is ever trapped

## fuzzy_or#for:ai in args/if:rv is False {trail}
this will stop updating if a None is ever trapped

## fuzzy_xor {doc}
Return None if any element of args is not True or False, else
    True (if there are an odd number of True elements), else False.

## fuzzy_nand {doc}
Return False if all args are True, True if they are all False,
    else None.

## Logic {doc}
Logical expression

## Logic.op_2class {lead}
{} 'op' -> LogicClass

## Logic.fromstring {doc}
Logic from string with space around & and | but none after !.

           e.g.

           !a & b | c
        

## Logic.fromstring#assign:lexpr {trail}
current logical expression

## Logic.fromstring#assign:schedop {trail}
scheduled operation

## Logic.fromstring#for:term in text.split()/if:term in '&|' {lead}
operation symbol

## Logic.fromstring#for:term in text.split()/if:schedop {lead}
already scheduled operation, e.g. '&'

## Logic.fromstring#for:term in text.split()/if:lexpr is not None {lead}
this should be atom

## Logic.fromstring#if:schedop is not None {lead}
let's check that we ended up in correct state

## Logic.fromstring#return {lead}
everything looks good now

## AndOr_Base.__new__#for:a in args~1/if:a == cls.op_x_notx/elif:a == (not cls.op_x_notx)/continue {trail}
skip this argument

## AndOr_Base.flatten#assign:args_queue {lead}
quick-n-dirty flattening for And and Or

## And._eval_propagate_not#return {lead}
!(a&b&c ...) == !a | !b | !c ...

## And.expand {lead}
(a|b|...) & c == (a&c) | (b&c) | ...

## And.expand#for:i, arg in enumerate(self.args) {lead}
first locate Or

## Or._eval_propagate_not#return {lead}
!(a|b|c ...) == !a & !b & !c ...

## Not.__new__#if:isinstance(arg, str)/elif:isinstance(arg, Logic)/assign:arg {lead}
XXX this is a hack to expand right from the beginning
