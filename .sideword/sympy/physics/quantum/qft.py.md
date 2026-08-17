---
style: plain
---

## <module> {doc}
An implementation of qubits and gates acting on them.

Todo:

* Update docstrings.
* Update tests.
* Implement apply using decompose.
* Implement represent using decompose or something smarter. For this to
  work we first have to implement represent for SWAP.
* Decide if we want upper index to be inclusive in the constructor.
* Fix the printing of Rk gates in plotting.


## RkGate {lead}
-----------------------------------------------------------------------------
Fourier stuff
-----------------------------------------------------------------------------

## RkGate {doc}
This is the R_k gate of the QTF.

## RkGate.__new__#assign:target {lead}
For small k, Rk gates simplify to other gates, using these
substitutions give us familiar results for the QFT for small numbers
of qubits.

## RkGate._eval_args#return {lead}
Fall back to this, because Gate._eval_args assumes that args is
all targets and can't contain duplicates.

## Fourier {doc}
Superclass of Quantum Fourier and Inverse Quantum Fourier Gates.

## Fourier._represent_ZGate {doc}

            Represents the (I)QFT In the Z Basis
        

## Fourier._represent_ZGate#assign:arrayFT {lead}
Make a matrix that has the basic Fourier Transform Matrix

## Fourier._represent_ZGate#if:self.label[0] != 0 {lead}
Embed the FT Matrix in a higher space, if necessary

## Fourier.size {doc}
Size is the size of the QFT matrix

## QFT {doc}
The forward quantum Fourier transform.

## QFT.decompose {doc}
Decomposes QFT into elementary gates.

## IQFT {doc}
The inverse quantum Fourier transform.

## IQFT.decompose {doc}
Decomposes IQFT into elementary gates.
