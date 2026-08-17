---
style: plain
---

## <module> {doc}
Demonstration of quantum dense coding.

## main#call:print~1 {lead~1}
Dense coding demo:

## main#call:print~1 {lead~2}
Assume Alice has the left QBit in psi

## main#call:print~2 {lead~1}
The corresponding gates applied to Alice's QBit are:
Identity Gate (1), Not Gate (X), Z Gate (Z), Z Gate and Not Gate (ZX)
Then there's the controlled not gate (with Alice's as control):CNOT(1, 0)
And the Hadamard gate applied to Alice's Qbit: H(1)

## main#call:print~2 {lead~2}
To Send Bob the message |0>|0>

## main#call:print~3 {lead}
To send Bob the message |0>|1>

## main#call:print~4 {lead}
To send Bob the message |1>|0>

## main#call:print~5 {lead}
To send Bob the message |1>|1>
