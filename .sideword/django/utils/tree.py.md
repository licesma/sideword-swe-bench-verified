---
style: plain
---

## <module> {doc}

A class for storing a tree graph. Primarily used for filter constructs in the
ORM.


## Node {doc}

    A single internal node in the tree graph. A Node should be viewed as a
    connection (the root) with the children being either leaf nodes or other
    Node instances.
    

## Node.default {lead}
Standard connector type. Clients usually won't use this at all and
subclasses will usually override the value.

## Node.__init__ {doc}

        Constructs a new Node. If no connector is given, the default will be
        used.
        

## Node._new_instance#decorator:classmethod {lead}
We need this because of django.db.models.query_utils.Q. Q. __init__() is
problematic, but it is a natural Node subclass in all other respects.

## Node._new_instance {doc}

        This is called to create a new instance of this class when we need new
        Nodes (or subclasses) in the internal code in this class. Normally, it
        just shadows __init__(). However, subclasses with an __init__ signature
        that is not an extension of Node.__init__ might need to implement this
        method to allow a Node to create a new instance of them (if they have
        any extra setting up to do).
        

## Node.__deepcopy__ {doc}

        Utility method used by copy.deepcopy().
        

## Node.__len__ {doc}

        The size of a node if the number of children it has.
        

## Node.__bool__ {doc}

        For truth value testing.
        

## Node.__nonzero__ {trail}
Python 2 compatibility

## Node.__contains__ {doc}

        Returns True is 'other' is a direct child of this instance.
        

## Node.add {doc}

        Combines this tree and the data represented by data using the
        connector conn_type. The combine is done by squashing the node other
        away if possible.

        This tree (self) will never be pushed to a child node of the
        combined tree, nor will the connector or negated properties change.

        The function returns a node which can be used in place of data
        regardless if the node other got squashed or not.

        If `squash` is False the data is prepared and added as a child to
        this tree without further logic.
        

## Node.add#if:self.connector == conn_type/if:isinstance(data, Node) and not data.negated and (data.connector == conn_type or len(data) == 1) {lead}
We can reuse self.children to append or squash the node other.

## Node.add#if:self.connector == conn_type/if:isinstance(data, Node) and not data.negated and (data.connector == conn_type or len(data) == 1)/call:self.children.extend {lead}
We can squash the other node's children directly into this
node. We are just doing (AB)(CD) == (ABCD) here, with the
addition that if the length of the other node is 1 the
connector doesn't matter. However, for the len(self) == 1
case we don't want to do the squashing, as it would alter
self.connector.

## Node.add#if:self.connector == conn_type/if:isinstance(data, Node) and not data.negated and (data.connector == conn_type or len(data) == 1)/else/call:self.children.append {lead}
We could use perhaps additional logic here to see if some
children could be used for pushdown here.

## Node.negate {doc}

        Negate the sense of the root connector.
        
