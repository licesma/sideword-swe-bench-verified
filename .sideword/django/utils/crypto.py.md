---
style: plain
---

## <module> {doc}

Django's standard crypto functions and utilities.


## <module>#try {lead}
Use the system PRNG if possible

## salted_hmac {doc}

    Returns the HMAC-SHA1 of 'value', using a key generated from key_salt and a
    secret (which defaults to settings.SECRET_KEY).

    A different key_salt should be passed in for every application of HMAC.
    

## salted_hmac#assign:key {lead}
We need to generate a derived key from our base key.  We can do this by
passing the key_salt and our base key through a pseudo-random function and
SHA1 works nicely.

## salted_hmac#return {lead}
If len(key_salt + secret) > sha_constructor().block_size, the above
line is redundant and could be replaced by key = key_salt + secret, since
the hmac module does the same thing for keys longer than the block size.
However, we need to ensure that we *always* do this.

## get_random_string {doc}

    Returns a securely generated random string.

    The default length of 12 with the a-z, A-Z, 0-9 character set returns
    a 71-bit value. log_2((26+26+10)^12) =~ 71 bits
    

## get_random_string#if:not using_sysrandom/call:random.seed {lead}
This is ugly, and a hack, but it makes things better than
the alternative of predictability. This re-seeds the PRNG
using a value that is hard for an attacker to predict, every
time a random string is required. This may change the
properties of the chosen random sequence slightly, but this
is better than absolute predictability.

## constant_time_compare~1 {lead}
Prefer the stdlib implementation, when available.

## constant_time_compare~2 {doc}

        Returns True if the two strings are equal, False otherwise.

        The time taken is independent of the number of characters that match.

        For the sake of simplicity, this function executes in constant time only
        when the two strings have the same length. It short-circuits when they
        have different lengths. Since Django only uses it to compare hashes of
        known expected length, this is acceptable.
        

## _bin_to_long {doc}

    Convert a binary string into a long integer

    This is a clever optimization for fast xor vector math
    

## _long_to_bin {doc}

    Convert a long integer into a binary string.
    hex_format_string is like "%020x" for padding 10 characters.
    

## pbkdf2~1 {doc}

        Implements PBKDF2 with the same API as Django's existing
        implementation, using the stdlib.

        This is used in Python 2.7.8+ and 3.4+.
        

## pbkdf2~2 {doc}

        Implements PBKDF2 as defined in RFC 2898, section 5.2

        HMAC+SHA256 is used as the default pseudo random function.

        As of 2014, 100,000 iterations was the recommended default which took
        100ms on a 2.7Ghz Intel i7 with an optimized implementation. This is
        probably the bare minimum for security given 1000 iterations was
        recommended in 2001. This code is very well optimized for CPython and
        is about five times slower than OpenSSL's implementation. Look in
        django.contrib.auth.hashers for the present default, it is lower than
        the recommended 100,000 because of the performance difference between
        this and an optimized implementation.
        
