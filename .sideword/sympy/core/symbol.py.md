---
style: plain
---

## Str {doc}

    Represents string in SymPy.

    Explanation
    ===========

    Previously, ``Symbol`` was used where string is needed in ``args`` of SymPy
    objects, e.g. denoting the name of the instance. However, since ``Symbol``
    represents mathematical scalar, this class should be used instead.

    

## _filter_assumptions {doc}
Split the given dict into assumptions and non-assumptions.
    Keys are taken as assumptions if they correspond to an
    entry in ``_assume_defined``.
    

## Symbol._sanitize {doc}
Remove None, covert values to bool, check commutativity *in place*.
        

## Symbol._sanitize#assign:is_commutative {lead}
be strict about commutativity: cannot be None

## Symbol._sanitize#for:key in list(assumptions.keys()) {lead}
sanitize other assumptions so 1 -> True and 0 -> False

## Symbol.__xnew__ {trail}
never cached (e.g. dummy)

## Symbol.__xnew__#assign:tmp_asm_copy {lead}
TODO: Issue #8873: Forcing the commutative assumption here means
later code such as ``srepr()`` cannot tell whether the user
specified ``commutative=True`` or omitted it.  To workaround this,
we keep a copy of the assumptions dict, then create the StdFactKB,
and finally overwrite its ``._generator`` with the dict copy.  This
is a bit of a hack because we assume StdFactKB merely copies the
given dict as ``._generator``, but future modification might, e.g.,
compute a minimal equivalent assumption set.

## Symbol.__xnew__#assign:is_commutative {lead}
be strict about commutativity

## Symbol.__xnew__#assign:obj._assumptions._generator {trail}
Issue #8873

## Symbol.__xnew_cached_ {trail}
symbols are always cached

## Symbol.__setstate__ {lead}
NOTE: __setstate__ is not needed for pickles created by __getnewargs_ex__
but was used before Symbol was changed to use __getnewargs_ex__ in v1.9.
Pickles created in previous SymPy versions will still need __setstate__
so that they can be unpickled in SymPy > v1.9.

## Symbol._hashable_content#return {lead}
Note: user-specified assumptions not hashed, just derived ones

## Symbol.as_dummy#return {lead}
only put commutativity in explicitly if it is False

## Symbol.binary_symbols {trail}
in this case, not always

## Dummy._count {lead}
In the rare event that a Dummy object needs to be recreated, both the
`name` and `dummy_index` should be passed.  This is used by `srepr` for
example:
>>> d1 = Dummy()
>>> d2 = eval(srepr(d1))
>>> d2 == d1
True

If a new session is started between `srepr` and `eval`, there is a very
small chance that `d2` will be equal to a previously-created Dummy.

## Wild.matches {lead}
TODO add check against another Wild

## symbols#if:isinstance(names, str)/assign:names~2 {lead}
split on commas

## symbols#if:isinstance(names, str)/for:i in range(len(names) - 1, -1, -1) {lead}
split on spaces

## symbols#if:isinstance(names, str)/for:name in names/for:i in range(len(split) - 1) {lead}
remove 1 layer of bounding parentheses around ranges

## symbols#if:isinstance(names, str)/for:name in names/for:s in split/if:':' in s/if:b[-1] in string.digits/else/call:split_list.append/arg:[string.ascii_letters[c] for c in range( string.ascii_letters.index(a), string.ascii_letters.index(b) + 1)] {trail}
inclusive

## var.traverse {doc}
Recursively inject symbols to the global namespace. 

## var#try/finally/del:frame {trail}
break cyclic dependencies as stated in inspect docs

## disambiguate#for:k in mapping/assign:mapk0 {lead}
the first or only symbol doesn't get subscripted but make
sure that it's a Symbol, not a Dummy

## disambiguate#for:k in mapping/assign:skip {lead}
the others get subscripts (and are made into Symbols)
