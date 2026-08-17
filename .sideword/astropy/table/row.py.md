---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Row.__eq__#if:self._table.masked/raise:ValueError {lead}
Sent bug report to numpy-discussion group on 2012-Oct-21, subject:
"Comparing rows in a structured masked array raises exception"
No response, so this is still unresolved.

## Row.__array__ {doc}
Support converting Row to np.array via np.array(table).

        Coercion to a different dtype via np.array(table, dtype) is not
        supported and will raise a ValueError.

        If the parent table is masked then the mask information is dropped.
        

## Row.as_void {doc}

        Returns a *read-only* copy of the row values in the form of np.void or
        np.ma.mvoid objects.  This corresponds to the object types returned for
        row indexing of a pure numpy structured array or masked array. This
        method is slow and its use is discouraged when possible.

        Returns
        -------
        void_row : np.void (unmasked) or np.ma.mvoid (masked)
            Copy of row values
        

## Row.as_void#if:self._table.masked/import:.table {lead}
The logic here is a little complicated to work around
bug in numpy < 1.8 (numpy/numpy#483).  Need to build up
a np.ma.mvoid object by hand.

## Row.as_void#if:self._table.masked/assign:masks {lead}
Make np.void version of masks.  Use the table dtype but
substitute bool for data type

## Row.as_void#if:self._table.masked/assign:row_vals {lead}
Make np.void version of values, and then the final mvoid row

## Row._base_repr_ {doc}

        Display row as a single-line table but with appropriate header line.
        
