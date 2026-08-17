---
style: plain
---

## <module> {doc}

=========================================
Placing date ticks using recurrence rules
=========================================

The `iCalender RFC`_ specifies *recurrence rules* (rrules), that define
date sequences. You can use rrules in Matplotlib to place date ticks.

This example sets custom date ticks on every 5th easter.

See https://dateutil.readthedocs.io/en/stable/rrule.html for help with rrules.

.. _iCalender RFC: https://tools.ietf.org/html/rfc5545


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## rule {lead}
tick every 5th easter

## s#arg:len(dates)/arg:dates {trail}
make up some random y values
