---
style: plain
---

## <module> {doc}
 A module for mapping operators to their corresponding eigenstates
and vice versa

It contains a global dictionary with eigenstate-operator pairings.
If a new state-operator pair is created, this dictionary should be
updated as well.

It also contains functions operators_to_state and state_to_operators
for mapping between the two. These can handle both classes and
instances of operators and states. See the individual function
descriptions for details.

TODO List:
- Update the dictionary with a complete list of state-operator pairs


## state_mapping {lead~1}
state_mapping stores the mappings between states and their associated
operators or tuples of operators. This should be updated when new
classes are written! Entries are of the form PxKet : PxOp or
something like 3DKet : (ROp, ThetaOp, PhiOp)

## state_mapping {lead~2}
frozenset is used so that the reverse mapping can be made
(regular sets are not hashable because they are mutable

## operators_to_state#if:isinstance(operators, set)/if:ops in op_mapping {trail}
ops is a list of classes in this case

## operators_to_state#if:isinstance(operators, set)/if:ops in op_mapping/try {lead}
Try to get an object from default instances of the
operators...if this fails, return the class

## state_to_operators#if:state in state_mapping {trail}
state is a class

## _make_default#try {lead}
XXX: Catching TypeError like this is a bad way of distinguishing between
classes and instances. The logic using this function should be rewritten
somehow.

## _get_state#try {lead}
Try to get a state instance from the operator INSTANCES.
If this fails, get the class

## _get_ops#try {lead}
Try to get operator instances from the state INSTANCE.
If this fails, just return the classes
