---
style: numpy
---

## <module>#import:numpy {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _searchsorted {doc}

    Call np.searchsorted or use a custom binary
    search if necessary.
    

## _searchsorted#assign:begin {lead}
Python binary search

## SortedArray {doc}

    Implements a sorted array container using
    a list of numpy arrays.

    Parameters
    ----------
    data : Table
        Sorted columns of the original table
    row_index : Column object
        Row numbers corresponding to data columns
    unique : bool
        Whether the values of the index must be unique.
        Defaults to False.
    

## SortedArray.add {doc}

        Add a new entry to the sorted array.

        Parameters
        ----------
        key : tuple
            Column values at the given row
        row : int
            Row number
        

## SortedArray.add#assign:pos/arg:key {trail}
first >= key

## SortedArray.add#if:self.unique and 0 <= pos < len(self.row_index) and all(self.data[pos][i] == key[i] for i in range(len(key)))/raise:ValueError {lead}
already exists

## SortedArray._get_key_slice {doc}

        Retrieve the ith slice of the sorted array
        from begin to end.
        

## SortedArray.find_pos {doc}

        Return the index of the largest key in data greater than or
        equal to the given key, data pair.

        Parameters
        ----------
        key : tuple
            Column key
        data : int
            Row number
        exact : bool
            If True, return the index of the given key in data
            or -1 if the key is not present.
        

## SortedArray.find_pos#if:not self.unique/assign:key {lead}
consider the row value as well

## SortedArray.find_pos#for:i in range(num_cols) {lead}
search through keys in lexicographic order

## SortedArray.find_pos#for:i in range(num_cols)/if:exact and (t == len(key_slice) or key_slice[t] != key[i]) {lead}
t is the smallest index >= key[i]

## SortedArray.find_pos#for:i in range(num_cols)/if:exact and (t == len(key_slice) or key_slice[t] != key[i])/return {lead}
no match

## SortedArray.find_pos#for:i in range(num_cols)/if:exact and (t == len(key_slice) or key_slice[t] != key[i])/elif:t == len(key_slice) or ( t == 0 and len(key_slice) > 0 and key[i] < key_slice[0] )/return {lead}
too small or too large

## SortedArray.find_pos#for:i in range(num_cols)/if:begin >= len(self.row_index) {trail}
greater than all keys

## SortedArray.find {doc}

        Find all rows matching the given key.

        Parameters
        ----------
        key : tuple
            Column values

        Returns
        -------
        matching_rows : list
            List of rows matching the input key
        

## SortedArray.find#for:i in range(self.num_cols) {lead}
search through keys in lexicographic order

## SortedArray.find#for:i in range(self.num_cols)/if:t == len(key_slice) or key_slice[t] != key[i] {lead}
t is the smallest index >= key[i]

## SortedArray.find#for:i in range(self.num_cols)/if:t == len(key_slice) or key_slice[t] != key[i]/return {lead}
no match

## SortedArray.find#for:i in range(self.num_cols)/if:t == len(key_slice) or key_slice[t] != key[i]/elif:t == 0 and len(key_slice) > 0 and key[i] < key_slice[0]/return {lead}
too small or too large

## SortedArray.find#for:i in range(self.num_cols)/if:begin >= len(self.row_index) {trail}
greater than all keys

## SortedArray.range {doc}

        Find values in the given range.

        Parameters
        ----------
        lower : tuple
            Lower search bound
        upper : tuple
            Upper search bound
        bounds : (2,) tuple of bool
            Indicates whether the search should be inclusive or
            exclusive with respect to the endpoints. The first
            argument corresponds to an inclusive lower bound,
            and the second argument to an inclusive upper bound.
        

## SortedArray.range#if:not bounds[0] and lower_bound == lower/assign:lower_pos {trail}
data[lower_pos] > lower

## SortedArray.range#if:upper_pos < len(self.row_index) {lead}
data[lower_pos] >= lower
data[upper_pos] >= upper

## SortedArray.range#if:upper_pos < len(self.row_index)/if:not bounds[1] and upper_bound == upper/assign:upper_pos {trail}
data[upper_pos] < upper

## SortedArray.range#if:upper_pos < len(self.row_index)/if:not bounds[1] and upper_bound == upper/elif:upper_bound > upper/assign:upper_pos {trail}
data[upper_pos] <= upper

## SortedArray.remove {doc}

        Remove the given entry from the sorted array.

        Parameters
        ----------
        key : tuple
            Column values
        data : int
            Row number

        Returns
        -------
        successful : bool
            Whether the entry was successfully removed
        

## SortedArray.remove#if:pos == -1 {trail}
key not found

## SortedArray.shift_left {doc}

        Decrement all row numbers greater than the input row.

        Parameters
        ----------
        row : int
            Input row number
        

## SortedArray.shift_right {doc}

        Increment all row numbers greater than or equal to the input row.

        Parameters
        ----------
        row : int
            Input row number
        

## SortedArray.replace_rows {doc}

        Replace all rows with the values they map to in the
        given dictionary. Any rows not present as keys in
        the dictionary will have their entries deleted.

        Parameters
        ----------
        row_map : dict
            Mapping of row numbers to new row numbers
        

## SortedArray.items {doc}

        Retrieve all array items as a list of pairs of the form
        [(key, [row 1, row 2, ...]), ...].
        

## SortedArray.sort {doc}

        Make row order align with key order.
        

## SortedArray.sorted_data {doc}

        Return rows in sorted order.
        

## SortedArray.__getitem__ {doc}

        Return a sliced reference to this sorted array.

        Parameters
        ----------
        item : slice
            Slice to use for referencing
        
