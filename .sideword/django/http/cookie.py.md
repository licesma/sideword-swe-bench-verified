---
style: plain
---

## _cookie_allows_colon_in_names {lead}
http://bugs.python.org/issue2193 is fixed in Python 3.3+.

## cookie_pickles_properly {lead}
Cookie pickling bug is fixed in Python 2.7.9 and Python 3.4.3+
http://bugs.python.org/issue22775

## SimpleCookie.__setitem__#if:isinstance(value, Morsel) {lead}
Apply the fix from http://bugs.python.org/issue22775 where
it's not fixed in Python itself

## SimpleCookie.__setitem__#if:isinstance(value, Morsel)/call:dict.__setitem__ {lead}
allow assignment of constructed Morsels (e.g. for pickling)

## SimpleCookie._BaseCookie__set {lead}
override private __set() method:
(needed for using our Morsel, and for laxness with CookieError

## parse_cookie {doc}

    Return a dictionary parsed from a `Cookie:` header string.
    

## parse_cookie#for:chunk in cookie.split(str(';'))/if:str('=') in chunk/else/assign:key, val {lead}
Assume an empty name per
https://bugzilla.mozilla.org/show_bug.cgi?id=169091

## parse_cookie#for:chunk in cookie.split(str(';'))/if:key or val/assign:cookiedict[key] {lead}
unquote using Python's algorithm.
