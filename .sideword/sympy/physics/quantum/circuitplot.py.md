---
style: plain
---

## <module> {doc}
Matplotlib based plotting of quantum circuits.

Todo:

* Optimize printing of large circuits.
* Get this to work with single gates.
* Do a better job checking the form of circuits to make sure it is a Mul of
  Gates.
* Get multi-target gates plotting.
* Get initial and final states to plot.
* Get measurements to plot. Might need to rethink measurement as a gate
  issue.
* Get scale and figsize to be handled in a better way.
* Write some tests/examples!


## matplotlib#arg:catch/item:RuntimeError {trail}
This is raised in environments that have no display.

## CircuitPlot {lead}
from matplotlib import rc
rc('text',usetex=True)

## CircuitPlot {doc}
A class for managing a circuit plot.

## CircuitPlot.update {doc}
Load the kwargs into the instance dict.

## CircuitPlot._create_grid {doc}
Create the grid of wires.

## CircuitPlot._create_figure {doc}
Create the main matplotlib figure.

## CircuitPlot._plot_wires {doc}
Plot the wires of the circuit diagram.

## CircuitPlot._plot_measured_wires#assign:dy {trail}
amount to shift wires when doubled

## CircuitPlot._plot_measured_wires#for:im in ismeasured {lead}
Plot doubled wires after they are measured

## CircuitPlot._plot_measured_wires#for:i,g in enumerate(self._gates()) {lead}
Also double any controlled lines off these wires

## CircuitPlot._gates {doc}
Create a list of all gates in the circuit plot.

## CircuitPlot._plot_gates {doc}
Iterate through the gates and plot each of them.

## CircuitPlot._measurements {doc}
Return a dict ``{i:j}`` where i is the index of the wire that has
        been measured, and j is the gate where the wire is measured.
        

## CircuitPlot._finish#for:o in self._figure.findobj() {lead}
Disable clipping to make panning work well for large circuits.

## CircuitPlot.one_qubit_box {doc}
Draw a box for a single qubit gate.

## CircuitPlot.two_qubit_box {doc}
Draw a box for a two qubit gate. Does not work yet.
        

## CircuitPlot.two_qubit_box#call:print~1 {lead}
x = self._gate_grid[gate_idx]
y = self._wire_grid[wire_idx]+0.5

## CircuitPlot.two_qubit_box#call:print~2/arg:self._wire_grid {post}
unused:
obj = self._axes.text(
    x, y, t,
    color='k',
    ha='center',
    va='center',
    bbox=dict(ec='k', fc='w', fill=True, lw=self.linewidth),
    size=self.fontsize
)

## CircuitPlot.control_line {doc}
Draw a vertical control line.

## CircuitPlot.control_point {doc}
Draw a control point.

## CircuitPlot.not_point {doc}
Draw a NOT gates as the circle with plus in the middle.

## CircuitPlot.swap_point {doc}
Draw a swap point as a cross.

## circuit_plot {doc}
Draw the circuit diagram for the circuit with nqubits.

    Parameters
    ==========

    c : circuit
        The circuit to plot. Should be a product of Gate instances.
    nqubits : int
        The number of qubits to include in the circuit. Must be at least
        as big as the largest ``min_qubits`` of the gates.
    

## Mz {doc}
Mock-up of a z measurement gate.

    This is in circuitplot rather than gate.py because it's not a real
    gate, it just draws one.
    

## Mx {doc}
Mock-up of an x measurement gate.

    This is in circuitplot rather than gate.py because it's not a real
    gate, it just draws one.
    

## CreateCGate {doc}
Use a lexical closure to make a controlled gate.
    
