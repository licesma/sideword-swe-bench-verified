---
style: plain
---

## <module> {doc}

Django's standard crypto functions and utilities.


## InvalidAlgorithm {doc}
Algorithm is not supported by hashlib.

## salted_hmac {doc}

    Return the HMAC of 'value', using a key generated from key_salt and a
    secret (which defaults to settings.SECRET_KEY). Default algorithm is SHA1,
    but any algorithm name supported by hashlib can be passed.

    A different key_salt should be passed in for every application of HMAC.
    

## salted_hmac#assign:key {lead}
We need to generate a derived key from our base key.  We can do this by
passing the key_salt and our base key through a pseudo-random function.

## salted_hmac#return {lead}
If len(key_salt + secret) > block size of the hash algorithm, the above
line is redundant and could be replaced by key = key_salt + secret, since
the hmac module does the same thing for keys longer than the block size.
However, we need to ensure that we *always* do this.

## get_random_string {doc}

    Return a securely generated random string.

    The bit length of the returned value can be calculated with the formula:
        log_2(len(allowed_chars)^length)

    For example, with default `allowed_chars` (26+26+10), this gives:
      * length: 12, bit length =~ 71 bits
      * length: 22, bit length =~ 131 bits
    

## constant_time_compare {doc}
Return True if the two strings are equal, False otherwise.

## pbkdf2 {doc}
Return the hash of password using pbkdf2.

## <module>#if:func_supports_parameter(hashlib.md5, 'usedforsecurity') {lead}
TODO: Remove when dropping support for PY38. inspect.signature() is used to
detect whether the usedforsecurity argument is available as this fix may also
have been applied by downstream package maintainers to other versions in
their repositories.
