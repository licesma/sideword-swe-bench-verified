---
style: plain
---

## CursorWrapper.__exit__#try {lead}
Ticket #17671 - Close instead of passing thru to avoid backend
specific behavior. Catch errors liberally because errors in cleanup
code aren't useful.

## CursorWrapper.callproc {lead}
The following methods cannot be implemented in __getattr__, because the
code must run when the method is invoked, not just when it is accessed.

## CursorDebugWrapper.execute {lead}
XXX callproc isn't instrumented at this time.

## CursorDebugWrapper.executemany#try/finally/try/except:TypeError {trail}
param_list could be an iterator

## typecast_date {lead}
\##############################################
Converters from database (string) to Python #
\##############################################

## typecast_date#return {trail}
returns None if s is null

## typecast_time {trail}
does NOT store time zone information

## typecast_time#if:'.' in seconds {trail}
check whether seconds have a fractional part

## typecast_timestamp {trail}
does NOT store time zone information

## typecast_timestamp#if:not s {lead}
"2005-07-29 15:48:00.590358-05"
"2005-07-29 09:56:00-05"

## typecast_timestamp#if:'-' in t {lead}
Extract timezone information, if it exists. Currently we just throw
it away, but in the future we may make use of it.

## typecast_timestamp#if:'.' in seconds {trail}
check whether seconds have a fractional part

## rev_typecast_decimal {lead}
\##############################################
Converters from Python to database (string) #
\##############################################

## truncate_name {doc}
Shortens a string to a repeatable mangled version with the given length.
    

## format_number {doc}

    Formats a number into a string with the requisite number of digits and
    decimal places.
    
