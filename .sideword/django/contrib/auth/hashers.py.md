---
style: plain
---

## UNUSABLE_PASSWORD_PREFIX {trail}
This will never be a valid encoded hash

## UNUSABLE_PASSWORD_SUFFIX_LENGTH {trail}
number of random chars to add after UNUSABLE_PASSWORD_PREFIX

## check_password {doc}

    Returns a boolean of whether the raw password matches the three
    part encoded digest.

    If setter is specified, it'll be called when you need to
    regenerate the password.
    

## check_password#if:not is_correct and not hasher_changed and must_update {lead}
If the hasher didn't change (we don't protect against enumeration if it
does) and the password should get updated, try to close the timing gap
between the work factor of the current encoded password and the default
work factor.

## make_password {doc}

    Turn a plain-text password into a hash for database storage

    Same as encode() but generates a new random salt.
    If password is None then a concatenation of
    UNUSABLE_PASSWORD_PREFIX and a random string will be returned
    which disallows logins. Additional random string reduces chances
    of gaining access to staff or superuser accounts.
    See ticket #20079 for more info.
    

## get_hasher {doc}

    Returns an instance of a loaded password hasher.

    If algorithm is 'default', the default hasher will be returned.
    This function will also lazy import hashers specified in your
    settings file if needed.
    

## identify_hasher {doc}

    Returns an instance of a loaded password hasher.

    Identifies hasher algorithm by examining encoded hash, and calls
    get_hasher() to return hasher. Raises ValueError if
    algorithm cannot be identified, or if hasher is not loaded.
    

## identify_hasher#if:(len(encoded) == 32 and '$' not in encoded) or (len(encoded) == 37 and encoded.startswith('md5$$')) {lead}
Ancient versions of Django created plain MD5 passwords and accepted
MD5 passwords with an empty salt.

## identify_hasher#if:(len(encoded) == 32 and '$' not in encoded) or (len(encoded) == 37 and encoded.startswith('md5$$'))/elif:len(encoded) == 46 and encoded.startswith('sha1$$') {lead}
Ancient versions of Django accepted SHA1 passwords with an empty salt.

## mask_hash {doc}

    Returns the given hash, with only the first ``show`` number shown. The
    rest are masked with ``char`` for security reasons.
    

## BasePasswordHasher {doc}

    Abstract base class for password hashers

    When creating your own hasher, you need to override algorithm,
    verify(), encode() and safe_summary().

    PasswordHasher objects are immutable.
    

## BasePasswordHasher.salt {doc}

        Generates a cryptographically secure nonce salt in ASCII
        

## BasePasswordHasher.verify {doc}

        Checks if the given password is correct
        

## BasePasswordHasher.encode {doc}

        Creates an encoded database value

        The result is normally formatted as "algorithm$salt$hash" and
        must be fewer than 128 characters.
        

## BasePasswordHasher.safe_summary {doc}

        Returns a summary of safe values

        The result is a dictionary and will be used where the password field
        must be displayed to construct a safe representation of the password.
        

## BasePasswordHasher.harden_runtime {doc}

        Bridge the runtime gap between the work factor supplied in `encoded`
        and the work factor suggested by this hasher.

        Taking PBKDF2 as an example, if `encoded` contains 20000 iterations and
        `self.iterations` is 30000, this method should run password through
        another 10000 iterations of PBKDF2. Similar approaches should exist
        for any hasher that has a work factor. If not, this method should be
        defined as a no-op to silence the warning.
        

## PBKDF2PasswordHasher {doc}

    Secure password hashing using the PBKDF2 algorithm (recommended)

    Configured to use PBKDF2 + HMAC + SHA256.
    The result is a 64 byte binary string.  Iterations may be changed
    safely but you must rename the algorithm if you change SHA256.
    

## PBKDF2SHA1PasswordHasher {doc}

    Alternate PBKDF2 hasher which uses SHA1, the default PRF
    recommended by PKCS #5. This is compatible with other
    implementations of PBKDF2, such as openssl's
    PKCS5_PBKDF2_HMAC_SHA1().
    

## Argon2PasswordHasher {doc}

    Secure password hashing using the argon2 algorithm.

    This is the winner of the Password Hashing Competition 2013-2015
    (https://password-hashing.net). It requires the argon2-cffi library which
    depends on native C code and might cause portability issues.
    

## Argon2PasswordHasher.harden_runtime#pass {lead}
The runtime for Argon2 is too complicated to implement a sensible
hardening algorithm.

## Argon2PasswordHasher._decode {doc}

        Split an encoded hash and return: (
            algorithm, variety, version, time_cost, memory_cost,
            parallelism, salt, data,
        ).
        

## Argon2PasswordHasher._decode#if:len(bits) == 5/assign:algorithm, variety, raw_params, salt, data {lead}
Argon2 < 1.3

## BCryptSHA256PasswordHasher {doc}

    Secure password hashing using the bcrypt algorithm (recommended)

    This is considered by many to be the most secure algorithm but you
    must first install the bcrypt library.  Please be warned that
    this library depends on native C code and might cause portability
    issues.
    

## BCryptSHA256PasswordHasher.encode#if:self.digest is not None {lead}
Hash the password prior to using bcrypt to prevent password
truncation as described in #20138.

## BCryptSHA256PasswordHasher.encode#if:self.digest is not None/assign:password {lead}
Use binascii.hexlify() because a hex encoded bytestring is
Unicode on Python 3.

## BCryptSHA256PasswordHasher.harden_runtime#assign:salt {trail}
Length of the salt in bcrypt.

## BCryptSHA256PasswordHasher.harden_runtime#assign:diff {lead}
work factor is logarithmic, adding one doubles the load.

## BCryptPasswordHasher {doc}

    Secure password hashing using the bcrypt algorithm

    This is considered by many to be the most secure algorithm but you
    must first install the bcrypt library.  Please be warned that
    this library depends on native C code and might cause portability
    issues.

    This hasher does not first hash the password which means it is subject to
    the 72 character bcrypt password truncation, most use cases should prefer
    the BCryptSHA256PasswordHasher.

    See: https://code.djangoproject.com/ticket/20138
    

## SHA1PasswordHasher {doc}

    The SHA1 password hashing algorithm (not recommended)
    

## MD5PasswordHasher {doc}

    The Salted MD5 password hashing algorithm (not recommended)
    

## UnsaltedSHA1PasswordHasher {doc}

    Very insecure algorithm that you should *never* use; stores SHA1 hashes
    with an empty salt.

    This class is implemented because Django used to accept such password
    hashes. Some older Django installs still have these values lingering
    around so we need to handle and upgrade them properly.
    

## UnsaltedMD5PasswordHasher {doc}

    Incredibly insecure algorithm that you should *never* use; stores unsalted
    MD5 hashes without the algorithm prefix, also accepts MD5 hashes with an
    empty salt.

    This class is implemented because Django used to store passwords this way
    and to accept such password hashes. Some older Django installs still have
    these values lingering around so we need to handle and upgrade them
    properly.
    

## CryptPasswordHasher {doc}

    Password hashing using UNIX crypt (not recommended)

    The crypt module is not supported on all platforms.
    

## CryptPasswordHasher.encode#assert:data is not None {trail}
A platform like OpenBSD with a dummy crypt module.

## CryptPasswordHasher.encode#return {lead}
we don't need to store the salt, but Django used to do this
