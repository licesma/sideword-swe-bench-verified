---
style: plain
---

## <module> {doc}

This file contains some classical ciphers and routines
implementing a linear-feedback shift register (LFSR)
and the Diffie-Hellman key exchange.

.. warning::

   This module is intended for educational purposes only. Do not use the
   functions in this module for real cryptographic applications. If you wish
   to encrypt real data, we recommend using something like the `cryptography
   <https://cryptography.io/en/latest/>`_ module.



## encipher_shift {lead}
\####### shift cipher examples ############

## encipher_rot13 {doc}

    Performs the ROT13 encryption on a given plaintext ``msg``.

    Notes
    =====

    ROT13 is a substitution cipher which substitutes each letter
    in the plaintext message for the letter furthest away from it
    in the English alphabet.

    Equivalently, it is just a Caeser (shift) cipher with a shift
    key of 13 (midway point of the alphabet).

    See Also
    ========

    decipher_rot13
    

## encipher_affine {lead}
\####### affine cipher examples ############

## encipher_affine {doc}

    Performs the affine cipher encryption on plaintext ``msg``, and
    returns the ciphertext.

    Encryption is based on the map `x \rightarrow ax+b` (mod `N`)
    where ``N`` is the number of characters in the alphabet.
    Decryption is based on the map `x \rightarrow cx+d` (mod `N`),
    where `c = a^{-1}` (mod `N`) and `d = -a^{-1}b` (mod `N`).
    In particular, for the map to be invertible, we need
    `\mathrm{gcd}(a, N) = 1` and an error will be raised if this is
    not true.

    Notes
    =====

    This is a straightforward generalization of the shift cipher with
    the added complexity of requiring 2 characters to be deciphered in
    order to recover the key.

    ALGORITHM:

        INPUT:

            ``msg``: string of characters that appear in ``symbols``

            ``a, b``: a pair integers, with ``gcd(a, N) = 1``
            (the secret key)

            ``symbols``: string of characters (default = uppercase
            letters). When no symbols are given, ``msg`` is converted
            to upper case letters and all other charactes are ignored.

        OUTPUT:

            ``ct``: string of characters (the ciphertext message)

        STEPS:
            0. Number the letters of the alphabet from 0, ..., N
            1. Compute from the string ``msg`` a list ``L1`` of
               corresponding integers.
            2. Compute from the list ``L1`` a new list ``L2``, given by
               replacing ``x`` by ``a*x + b (mod N)``, for each element
               ``x`` in ``L1``.
            3. Compute from the list ``L2`` a string ``ct`` of
               corresponding letters.

    See Also
    ========
    decipher_affine

    

## encipher_atbash {doc}

    Enciphers a given ``msg`` into its Atbash ciphertext and returns it.

    Notes
    =====

    Atbash is a substitution cipher originally used to encrypt the Hebrew
    alphabet. Atbash works on the principle of mapping each alphabet to its
    reverse / counterpart (i.e. a would map to z, b to y etc.)

    Atbash is functionally equivalent to the affine cipher with ``a = 25``
    and ``b = 25``

    See Also
    ========

    decipher_atbash
    

## encipher_substitution {lead}
\################### substitution cipher ###########################

## encipher_vigenere {lead}
\#####################################################################
\################### Vigenère cipher examples ########################
\#####################################################################

## decipher_vigenere#assign:N/arg:A {trail}
normally, 26

## encipher_hill {lead}
\################### Hill cipher  ########################

## encipher_hill {doc}

    Return the Hill cipher encryption of ``msg``.

    Notes
    =====

    The Hill cipher [1]_, invented by Lester S. Hill in the 1920's [2]_,
    was the first polygraphic cipher in which it was practical
    (though barely) to operate on more than three symbols at once.
    The following discussion assumes an elementary knowledge of
    matrices.

    First, each letter is first encoded as a number starting with 0.
    Suppose your message `msg` consists of `n` capital letters, with no
    spaces. This may be regarded an `n`-tuple M of elements of
    `Z_{26}` (if the letters are those of the English alphabet). A key
    in the Hill cipher is a `k x k` matrix `K`, all of whose entries
    are in `Z_{26}`, such that the matrix `K` is invertible (i.e., the
    linear transformation `K: Z_{N}^k \rightarrow Z_{N}^k`
    is one-to-one).

    ALGORITHM:

        INPUT:

            ``msg``: plaintext message of `n` upper-case letters

            ``key``: a `k x k` invertible matrix `K`, all of whose
            entries are in `Z_{26}` (or whatever number of symbols
            are being used).

            ``pad``: character (default "Q") to use to make length
            of text be a multiple of ``k``

        OUTPUT:

            ``ct``: ciphertext of upper-case letters

        STEPS:
            0. Number the letters of the alphabet from 0, ..., N
            1. Compute from the string ``msg`` a list ``L`` of
               corresponding integers. Let ``n = len(L)``.
            2. Break the list ``L`` up into ``t = ceiling(n/k)``
               sublists ``L_1``, ..., ``L_t`` of size ``k`` (with
               the last list "padded" to ensure its size is
               ``k``).
            3. Compute new list ``C_1``, ..., ``C_t`` given by
               ``C[i] = K*L_i`` (arithmetic is done mod N), for each
               ``i``.
            4. Concatenate these into a list ``C = C_1 + ... + C_t``.
            5. Compute from ``C`` a string ``ct`` of corresponding
               letters. This has length ``k*t``.

    References
    ==========

    .. [1] en.wikipedia.org/wiki/Hill_cipher
    .. [2] Lester S. Hill, Cryptography in an Algebraic Alphabet,
       The American Mathematical Monthly Vol.36, June-July 1929,
       pp.306-312.

    See Also
    ========
    decipher_hill

    

## encipher_bifid {lead}
\################### Bifid cipher  ########################

## encipher_bifid {doc}

    Performs the Bifid cipher encryption on plaintext ``msg``, and
    returns the ciphertext.

    This is the version of the Bifid cipher that uses an `n \times n`
    Polybius square.

        INPUT:

            ``msg``: plaintext string

            ``key``: short string for key; duplicate characters are
            ignored and then it is padded with the characters in
            ``symbols`` that were not in the short key

            ``symbols``: `n \times n` characters defining the alphabet
            (default is string.printable)

        OUTPUT:

            ciphertext (using Bifid5 cipher without spaces)

    See Also
    ========
    decipher_bifid, encipher_bifid5, encipher_bifid6

    

## encipher_bifid#assign:row_col {lead}
the fractionalization

## decipher_bifid#assign:row_col {lead}
the reverse fractionalization

## encipher_bifid6 {doc}

    Performs the Bifid cipher encryption on plaintext ``msg``, and
    returns the ciphertext.

    This is the version of the Bifid cipher that uses the `6 \times 6`
    Polybius square.

    INPUT:

        ``msg``: plaintext string (digits okay)

        ``key``: short string for key (digits okay). If ``key`` is
        less than 36 characters long, the square will be filled with
        letters A through Z and digits 0 through 9.

    OUTPUT:

        ciphertext from Bifid cipher (all caps, no spaces)

    See Also
    ========
    decipher_bifid6, encipher_bifid

    

## rsa_public_key {lead}
\################### RSA  #############################

## kid_rsa_public_key {lead}
\################### kid krypto (kid RSA) #############################

## morse_char {lead}
\################### Morse Code ######################################

## encode_morse#assign:msg~1 {lead}
normalize whitespace

## encode_morse#assign:chars {lead}
omit unmapped chars

## lfsr_sequence {lead}
\################### LFSRs  ##########################################

## lfsr_sequence#return {trail}
use [x.to_int() for x in L] for int version

## lfsr_autocorrelation#assign:L0 {trail}
slices makes a copy

## lfsr_connection_polynomial#assign:p {lead}
Initialization:

## elgamal_private_key {lead}
\################### ElGamal  #############################

## dh_private_key {lead}
\############### Diffie-Hellman Key Exchange  #########################

## _legendre {lead}
\############### Goldwasser-Micali Encryption  #########################

## _legendre {doc}

    Returns the legendre symbol of a and p
    assuming that p is a prime

    i.e. 1 if a is a quadratic residue mod p
        -1 if a is not a quadratic residue mod p
         0 if a is divisible by p

    Parameters
    ==========

    a : int the number to test
    p : the prime to test a against

    Returns
    =======

    legendre symbol (a / p) (int)

    

## gm_private_key {doc}

    Check if p and q can be used as private keys for
    the Goldwasser-Micali encryption. The method works
    roughly as follows.

    Pick two large primes p ands q. Call their product N.
    Given a message as an integer i, write i in its
    bit representation b_0,...,b_n. For each k,

     if b_k = 0:
        let a_k be a random square
        (quadratic residue) modulo p * q
        such that jacobi_symbol(a, p * q) = 1
     if b_k = 1:
        let a_k be a random non-square
        (non-quadratic residue) modulo p * q
        such that jacobi_symbol(a, p * q) = 1

    return [a_1, a_2,...]

    b_k can be recovered by checking whether or not
    a_k is a residue. And from the b_k's, the message
    can be reconstructed.

    The idea is that, while jacobi_symbol(a, p * q)
    can be easily computed (and when it is equal to -1 will
    tell you that a is not a square mod p * q), quadratic
    residuosity modulo a composite number is hard to compute
    without knowing its factorization.

    Moreover, approximately half the numbers coprime to p * q have
    jacobi_symbol equal to 1. And among those, approximately half
    are residues and approximately half are not. This maximizes the
    entropy of the code.

    Parameters
    ==========

    p, q, a : initialization variables

    Returns
    =======

    p, q : the input value p and q

    Raises
    ======

    ValueError : if p and q are not distinct odd primes

    

## gm_public_key {doc}

    Compute public keys for p and q.
    Note that in Goldwasser-Micali Encrpytion,
    public keys are randomly selected.

    Parameters
    ==========

    p, q, a : (int) initialization variables

    Returns
    =======

    (a, N) : tuple[int]
        a is the input a if it is not None otherwise
        some random integer coprime to p and q.

        N is the product of p and q
    

## encipher_gm {doc}

    Encrypt integer 'i' using public_key 'key'
    Note that gm uses random encrpytion.

    Parameters
    ==========

    i: (int) the message to encrypt
    key: Tuple (a, N) the public key

    Returns
    =======

    List[int] the randomized encrpyted message.

    

## decipher_gm {doc}

    Decrypt message 'message' using public_key 'key'.

    Parameters
    ==========

    List[int]: the randomized encrpyted message.
    key: Tuple (p, q) the private key

    Returns
    =======

    i (int) the encrpyted message
    

## bg_private_key {lead}
\############### Blum–Goldwasser cryptosystem  #########################

## bg_private_key {doc}

    Check if p and q can be used as private keys for
    the Blum–Goldwasser cryptosystem.

    The three necessary checks for p and q to pass
    so that they can be used as private keys:

        1. p and q must both be prime
        2. p and q must be distinct
        3. p and q must be congruent to 3 mod 4

    Parameters
    ==========

    p, q : the keys to be checked

    Returns
    =======

    p, q : input values

    Raises
    ======

    ValueError : if p and q do not pass the above conditions

    

## bg_public_key {doc}

    Calculates public keys from private keys.

    The function first checks the validity of
    private keys passed as arguments and
    then returns their product.

    Parameters
    ==========

    p, q : the private keys

    Returns
    =======

    N : the public key
    

## encipher_bg {doc}

    Encrypts the message using public key and seed.

    ALGORITHM:
        1. Encodes i as a string of L bits, m.
        2. Select a random element r, where 1 < r < key, and computes
           x = r^2 mod key.
        3. Use BBS pseudo-random number generator to generate L random bits, b,
        using the initial seed as x.
        4. Encrypted message, c_i = m_i XOR b_i, 1 <= i <= L.
        5. x_L = x^(2^L) mod key.
        6. Return (c, x_L)

    Parameters
    ==========

    i : message, a non-negative integer
    key : the public key

    Returns
    =======

    (encrypted_message, x_L) : Tuple

    Raises
    ======

    ValueError : if i is negative
    

## decipher_bg {doc}

    Decrypts the message using private keys.

    ALGORITHM:
        1. Let, c be the encrypted message, y the second number received,
        and p and q be the private keys.
        2. Compute, r_p = y^((p+1)/4 ^ L) mod p and
        r_q = y^((q+1)/4 ^ L) mod q.
        3. Compute x_0 = (q(q^-1 mod p)r_p + p(p^-1 mod q)r_q) mod N.
        4. From, recompute the bits using the BBS generator, as in the
        encryption algorithm.
        5. Compute original message by XORing c and b.

    Parameters
    ==========

    message : Tuple of encrypted message and a non-negative integer.
    key : Tuple of private keys

    Returns
    =======

    orig_msg : The original message
    
