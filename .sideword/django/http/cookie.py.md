---
style: plain
---

## SimpleCookie {lead}
For backwards compatibility in Django 2.1.

## parse_cookie {doc}

    Return a dictionary parsed from a `Cookie:` header string.
    

## parse_cookie#for:chunk in cookie.split(';')/if:'=' in chunk/else/assign:key, val {lead}
Assume an empty name per
https://bugzilla.mozilla.org/show_bug.cgi?id=169091

## parse_cookie#for:chunk in cookie.split(';')/if:key or val/assign:cookiedict[key] {lead}
unquote using Python's algorithm.
