---
style: plain
---

## Density._eval_args#assign:args {lead}
call this to qsympify the args

## Density._eval_args#for:arg in args/if:not (isinstance(arg, Tuple) and len(arg) == 2) {lead}
Check if arg is a tuple

## Density.doit#for:(state, prob) in self.args/assign:state {trail}
needed to break up (a+b)*c

## Density._generate_outer_prod#if:isinstance(nc_part1[0], TensorProduct) and len(nc_part1) == 1 and len(nc_part2) == 1 {lead}
Muls of Tensor Products should be expanded
before this function is called

## Density.entropy {doc}
 Compute the entropy of a density matrix.

        Refer to density.entropy() method  for examples.
        

## entropy#if:isinstance(density, Density)/assign:density/arg:density {trail}
represent in Matrix
