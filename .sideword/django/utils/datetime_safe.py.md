---
style: plain
---

## <module> {lead}
These classes override date and datetime to ensure that strftime('%Y')
returns four digits (with leading zeros) on years < 1000.
https://bugs.python.org/issue13305

Based on code submitted to comp.lang.python by Andrew Dalke

>>> datetime_safe.date(10, 8, 2).strftime("%Y/%m/%d was a %A")
'0010/08/02 was a Monday'

## new_date {doc}
Generate a safe date from a datetime.date object.

## new_datetime {doc}

    Generate a safe datetime from a datetime.date or datetime.datetime object.
    

## _illegal_formatting {lead}
This library does not support strftime's "%s" or "%y" format strings.
Allowed if there's an even number of "%"s because they are escaped.

## _findall#assign:sites {lead}
Also finds overlaps

## strftime#assign:delta {lead}
For every non-leap year century, advance by
6 years to get into the 28-year repeat cycle

## strftime#assign:year~3 {lead}
Move to around the year 2000
