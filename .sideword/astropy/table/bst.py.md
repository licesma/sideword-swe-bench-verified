---
style: numpy
---

## <module>#import:operator {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## MaxValue {doc}

    Represents an infinite value for purposes
    of tuple comparison.
    

## MinValue {doc}

    The opposite of MaxValue, i.e. a representation of
    negative infinity.
    

## Epsilon {doc}

    Represents the "next largest" version of a given value,
    so that for all valid comparisons we have
    x < y < Epsilon(y) < z whenever x < y < z and x, z are
    not Epsilon objects.

    Parameters
    ----------
    val : object
        Original value
    

## Node {doc}

    An element in a binary search tree, containing
    a key, data, and references to children nodes and
    a parent node.

    Parameters
    ----------
    key : tuple
        Node key
    data : list or int
        Node data
    

## Node.__init__ {lead}
each node has a key and data list

## Node.replace {doc}

        Replace this node's child with a new child.
        

## Node.remove {doc}

        Remove the given child.
        

## Node.set {doc}

        Copy the given node.
        

## BST {doc}

    A basic binary search tree in pure Python, used
    as an engine for indexing.

    Parameters
    ----------
    data : Table
        Sorted columns of the original table
    row_index : Column object
        Row numbers corresponding to data columns
    unique : bool (defaults to False)
        Whether the values of the index must be unique
    

## BST.add {doc}

        Add a key, data pair.
        

## BST.add#while:True/if:node < curr_node/else {trail}
add data to node

## BST.find {doc}

        Return all data values corresponding to a given key.

        Parameters
        ----------
        key : tuple
            Input key

        Returns
        -------
        data_vals : list
            List of rows corresponding to the input key
        

## BST.find_node {doc}

        Find the node associated with the given key.
        

## BST.shift_left {doc}

        Decrement all rows larger than the given row.
        

## BST.shift_right {doc}

        Increment all rows greater than or equal to the given row.
        

## BST._find_recursive#try/except:TypeError {trail}
wrong key type

## BST.traverse {doc}

        Return nodes of the BST in the given order.

        Parameters
        ----------
        order : str
            The order in which to recursively search the BST.
            Possible values are:
            "preorder": current node, left subtree, right subtree
            "inorder": left subtree, current node, right subtree
            "postorder": left subtree, right subtree, current node
        

## BST.items {doc}

        Return BST items in order as (key, data) pairs.
        

## BST.sort {doc}

        Make row order align with key order.
        

## BST.sorted_data {doc}

        Return BST rows sorted by key values.
        

## BST.remove {doc}

        Remove data corresponding to the given key.

        Parameters
        ----------
        key : tuple
            The key to remove
        data : int or None
            If None, remove the node corresponding to the given key.
            If not None, remove only the given data value from the node.

        Returns
        -------
        successful : bool
            True if removal was successful, false otherwise
        

## BST.remove#if:node.left is None and node.right is None/else/assign:curr_node {lead}
find largest element of left subtree

## BST.is_valid {doc}

        Returns whether this is a valid BST.
        

## BST.range {doc}

        Return all nodes with keys in the given range.

        Parameters
        ----------
        lower : tuple
            Lower bound
        upper : tuple
            Upper bound
        bounds : tuple (x, y) of bools
            Indicates whether the search should be inclusive or
            exclusive with respect to the endpoints. The first
            argument x corresponds to an inclusive lower bound,
            and the second argument y to an inclusive upper bound.
        

## BST.range_nodes {doc}

        Return nodes in the given range.
        

## BST.range_nodes#assign:op1 {lead}
op1 is <= or <, op2 is >= or >

## BST.same_prefix {doc}

        Assuming the given value has smaller length than keys, return
        nodes whose keys have this value as a prefix.
        

## BST.height {doc}

        Return the BST height.
        

## BST.replace_rows {doc}

        Replace all rows with the values they map to in the
        given dictionary. Any rows not present as keys in
        the dictionary will have their nodes deleted.

        Parameters
        ----------
        row_map : dict
            Mapping of row numbers to new row numbers
        

## FastBase {doc}

    A fast binary search tree implementation for indexing,
    using the bintrees library.

    Parameters
    ----------
    data : Table
        Sorted columns of the original table
    row_index : Column object
        Row numbers corresponding to data columns
    unique : bool (defaults to False)
        Whether the values of the index must be unique
    

## FastBase.add {doc}

        Add a key, value pair.
        

## FastBase.add#if:self.unique/if:key in self.data/raise:ValueError {lead}
already exists

## FastBase.find {doc}

        Find rows corresponding to the given key.
        

## FastBase.find#if:self.unique/assign:rows {lead}
only one row

## FastBase.remove {doc}

        Remove data from the given key.
        

## FastBase.shift_left {doc}

        Decrement rows larger than the given row.
        

## FastBase.shift_right {doc}

        Increment rows greater than or equal to the given row.
        

## FastBase.traverse {doc}

        Return all nodes in this BST.
        

## FastBase.items {doc}

        Return a list of key, data tuples.
        

## FastBase.sort {doc}

        Make row order align with key order.
        

## FastBase.sorted_data {doc}

        Return a list of rows in order sorted by key.
        

## FastBase.range {doc}

        Return row values in the given range.
        

## FastBase.range#if:not bounds[0] {lead}
we need Epsilon since bintrees searches for
lower <= key < upper, while we might want lower <= key <= upper
or similar

## FastBase.range#if:not bounds[0] {trail}
lower < key

## FastBase.range#if:bounds[1] {trail}
key <= upper

## FastBase.replace_rows {doc}

        Replace rows with the values in row_map.
        

## <module>#try/import:bintrees {lead}
bintrees is an optional dependency
