---
style: plain
---

## <module> {doc}
Shor's algorithm and helper functions.

Todo:

* Get the CMod gate working again using the new Gate API.
* Fix everything.
* Update docstrings and reformat.
* Remove print statements. We may want to think about a better API for this.


## CMod {doc}
A controlled mod gate.

    This is black box controlled Mod function for use by shor's algorithm.
    TODO implement a decompose property that returns how to do this in terms
    of elementary gates
    

## CMod._eval_args#raise:NotImplementedError {lead}
t = args[0]
a = args[1]
N = args[2]

## CMod.t {doc}
Size of 1/2 input register.  First 1/2 holds output.

## CMod.a {doc}
Base of the controlled mod function.

## CMod.N {doc}
N is the type of modular arithmetic we are doing.

## CMod._apply_operator_Qubit {doc}

            This directly calculates the controlled mod of the second half of
            the register and puts it in the second
            This will look pretty when we get Tensor Symbolically working
        

## CMod._apply_operator_Qubit#for:i in range(self.t) {lead}
Determine the value stored in high memory.

## CMod._apply_operator_Qubit#assign:out {lead}
The value to go in low memory will be out.

## CMod._apply_operator_Qubit#assign:outarray {lead}
Create array for new qbit-ket which will have high memory unaffected

## CMod._apply_operator_Qubit#for:i in reversed(range(self.t)) {lead}
Place out in low memory

## shor {doc}
This function implements Shor's factoring algorithm on the Integer N

    The algorithm starts by picking a random number (a) and seeing if it is
    coprime with N. If it isn't, then the gcd of the two numbers is a factor
    and we are done. Otherwise, it begins the period_finding subroutine which
    finds the period of a in modulo N arithmetic. This period, if even, can
    be used to calculate factors by taking a**(r/2)-1 and a**(r/2)+1.
    These values are returned.
    

## getr#assign:total {lead}
Now convert into r

## period_find {doc}
Finds the period of a in modulo N arithmetic

    This is quantum part of Shor's algorithm.It takes two registers,
    puts first in superposition of states with Hadamards so: ``|k>|0>``
    with k being all possible choices. It then does a controlled mod and
    a QFT to determine the order of a.
    

## period_find#assign:t {lead}
picks out t's such that maintains accuracy within epsilon

## period_find#assign:start {lead}
make the first half of register be 0's |000...000>

## period_find#assign:factor {lead}
Put second half into superposition of states so we have |1>x|0> + |2>x|0> + ... |k>x>|0> + ... + |2**n-1>x|0>

## period_find#assign:circuit~2 {lead}
Controlled second half of register so that we have:
|1>x|a**1 %N> + |2>x|a**2 %N> + ... + |k>x|a**k %N >+ ... + |2**n-1=k>x|a**k % n>

## period_find#assign:circuit~3 {lead}
will measure first half of register giving one of the a**k%N's

## period_find#assign:circuit~4 {lead}
Now apply Inverse Quantum Fourier Transform on the second half of the register

## period_find#assign:g {lead}
turn answer into r using continued fractions
