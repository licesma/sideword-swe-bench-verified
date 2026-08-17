from __future__ import print_function, division

import math
import random

from sympy import Mul, S
from sympy import log, sqrt
from sympy.core.numbers import igcd
from sympy.core.compatibility import range
from sympy.ntheory import continued_fraction_periodic as continued_fraction
from sympy.utilities.iterables import variations

from sympy.physics.quantum.gate import Gate
from sympy.physics.quantum.qubit import Qubit, measure_partial_oneshot
from sympy.physics.quantum.qapply import qapply
from sympy.physics.quantum.qft import QFT
from sympy.physics.quantum.qexpr import QuantumError


class OrderFindingException(QuantumError):
    pass


class CMod(Gate):

    @classmethod
    def _eval_args(cls, args):
        raise NotImplementedError('The CMod gate has not been completed.')

    @property
    def t(self):
        return self.label[0]

    @property
    def a(self):
        return self.label[1]

    @property
    def N(self):
        return self.label[2]

    def _apply_operator_Qubit(self, qubits, **options):
        n = 1
        k = 0
        for i in range(self.t):
            k = k + n*qubits[self.t + i]
            n = n*2

        out = int(self.a**k % self.N)

        outarray = list(qubits.args[0][:self.t])

        for i in reversed(range(self.t)):
            outarray.append((out >> i) & 1)

        return Qubit(*outarray)


def shor(N):
    a = random.randrange(N - 2) + 2
    if igcd(N, a) != 1:
        print("got lucky with rand")
        return igcd(N, a)
    print("a= ", a)
    print("N= ", N)
    r = period_find(a, N)
    print("r= ", r)
    if r % 2 == 1:
        print("r is not even, begin again")
        shor(N)
    answer = (igcd(a**(r/2) - 1, N), igcd(a**(r/2) + 1, N))
    return answer


def getr(x, y, N):
    fraction = continued_fraction(x, y)
    total = ratioize(fraction, N)
    return total


def ratioize(list, N):
    if list[0] > N:
        return S.Zero
    if len(list) == 1:
        return list[0]
    return list[0] + ratioize(list[1:], N)


def period_find(a, N):
    epsilon = .5
    t = int(2*math.ceil(log(N, 2)))
    start = [0 for x in range(t)]
    factor = 1/sqrt(2**t)
    qubits = 0
    for arr in variations(range(2), t, repetition=True):
        qbitArray = arr + start
        qubits = qubits + Qubit(*qbitArray)
    circuit = (factor*qubits).expand()
    circuit = CMod(t, a, N)*circuit
    circuit = qapply(circuit)
    print("controlled Mod'd")
    for i in range(t):
        circuit = measure_partial_oneshot(circuit, i)
    print("measured 1")
    circuit = qapply(QFT(t, t*2).decompose()*circuit, floatingPoint=True)
    print("QFT'd")
    for i in range(t):
        circuit = measure_partial_oneshot(circuit, i + t)
    print(circuit)
    if isinstance(circuit, Qubit):
        register = circuit
    elif isinstance(circuit, Mul):
        register = circuit.args[-1]
    else:
        register = circuit.args[-1].args[-1]

    print(register)
    n = 1
    answer = 0
    for i in range(len(register)/2):
        answer += n*register[i + t]
        n = n << 1
    if answer == 0:
        raise OrderFindingException(
            "Order finder returned 0. Happens with chance %f" % epsilon)
    g = getr(answer, 2**t, N)
    print(g)
    return g
