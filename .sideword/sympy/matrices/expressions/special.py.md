---
style: plain
---

## ZeroMatrix._eval_power#if:(exp < 0) == True {lead}
exp = -1, 0, 1 are already handled at this stage

## GenericZeroMatrix {doc}

    A zero matrix without a specified shape

    This exists primarily so MatAdd() with no arguments can return something
    meaningful.
    

## GenericZeroMatrix.__new__#return {lead}
super(ZeroMatrix, cls) instead of super(GenericZeroMatrix, cls)
because ZeroMatrix.__new__ doesn't have the same signature

## GenericZeroMatrix.__eq__ {lead}
Avoid Matrix.__eq__ which might call .shape

## GenericIdentity {doc}

    An identity matrix without a specified shape

    This exists primarily so MatMul() with no arguments can return something
    meaningful.
    

## GenericIdentity.__new__#return {lead}
super(Identity, cls) instead of super(GenericIdentity, cls) because
Identity.__new__ doesn't have the same signature

## GenericIdentity.__eq__ {lead}
Avoid Matrix.__eq__ which might call .shape

## OneMatrix {doc}

    Matrix whose all entries are ones.
    

## OneMatrix._eval_power#if:self._is_1x1() == True {lead}
exp = -1, 0, 1 are already handled at this stage

## OneMatrix._is_1x1 {doc}
Returns true if the matrix is known to be 1x1
