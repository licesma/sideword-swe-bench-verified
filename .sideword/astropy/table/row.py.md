---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Row.__init__#assign:index {lead}
Ensure that the row index is a valid index (int)

## Row._index {lead}
Finally, ensure the index is positive [#8422] and set Row attributes

## Row.__getitem__#try/assign:out {lead}
Try the most common use case of accessing a single column in the Row.
Bypass the TableColumns __getitem__ since that does more testing
and allows a list of tuple or str, which is not the right thing here.

## Row.__getitem__#try/except:(KeyError, TypeError)/if:self._table._is_list_or_tuple_of_str(item)/else/assign:out {lead}
This is only to raise an exception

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
        void_row : ``numpy.void`` or ``numpy.ma.mvoid``
            Copy of row values.
            ``numpy.void`` if unmasked, ``numpy.ma.mvoid`` else.
        

## Row._base_repr_ {doc}

        Display row as a single-line table but with appropriate header line.
        
