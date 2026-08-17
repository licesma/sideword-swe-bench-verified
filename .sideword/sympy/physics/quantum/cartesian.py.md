---
style: plain
---

## <module> {doc}
Operators and states for 1D cartesian position and momentum.

TODO:

* Add 3D classes to mappings in operatorset.py



## XOp {lead}
-------------------------------------------------------------------------
Position operators
-------------------------------------------------------------------------

## XOp {doc}
1D cartesian position operator.

## YOp {doc}
 Y cartesian coordinate operator (for 2D or 3D systems) 

## ZOp {doc}
 Z cartesian coordinate operator (for 3D systems) 

## PxOp {lead}
-------------------------------------------------------------------------
Momentum operators
-------------------------------------------------------------------------

## PxOp {doc}
1D cartesian momentum operator.

## XKet {lead}
-------------------------------------------------------------------------
Position eigenstates
-------------------------------------------------------------------------

## XKet {doc}
1D cartesian position eigenket.

## XKet.position {doc}
The position of the state.

## XBra {doc}
1D cartesian position eigenbra.

## XBra.position {doc}
The position of the state.

## PositionState3D {doc}
 Base class for 3D cartesian position eigenstates 

## PositionState3D.position_x {doc}
 The x coordinate of the state 

## PositionState3D.position_y {doc}
 The y coordinate of the state 

## PositionState3D.position_z {doc}
 The z coordinate of the state 

## PositionKet3D {doc}
 3D cartesian position eigenket 

## PositionBra3D {lead}
XXX: The type:ignore here is because mypy gives Definition of
"_state_to_operators" in base class "PositionState3D" is incompatible with
definition in base class "BraBase"

## PositionBra3D {doc}
 3D cartesian position eigenbra 

## PxKet {lead}
-------------------------------------------------------------------------
Momentum eigenstates
-------------------------------------------------------------------------

## PxKet {doc}
1D cartesian momentum eigenket.

## PxKet.momentum {doc}
The momentum of the state.

## PxBra {doc}
1D cartesian momentum eigenbra.

## PxBra.momentum {doc}
The momentum of the state.

## _enumerate_continuous_1D {lead}
-------------------------------------------------------------------------
Global helper functions
-------------------------------------------------------------------------
