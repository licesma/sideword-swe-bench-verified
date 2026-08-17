---
style: plain
---

## BadSignature {doc}
Signature does not match.

## SignatureExpired {doc}
Signature timestamp is older than required max_age.

## get_cookie_signer#assign:key/arg:settings.SECRET_KEY {trail}
SECRET_KEY may be str or bytes.

## JSONSerializer {doc}

    Simple wrapper around json to be used in signing.dumps and
    signing.loads.
    

## dumps {doc}

    Return URL-safe, hmac signed base64 compressed JSON string. If key is
    None, use settings.SECRET_KEY instead. The hmac algorithm is the default
    Signer algorithm.

    If compress is True (not the default), check if compressing using zlib can
    save some space. Prepend a '.' to signify compression. This is included
    in the signature, to protect against zip bombs.

    Salt can be used to namespace the hash, so that a signed string is
    only valid for a given namespace. Leaving this at the default
    value or re-using a salt value across different parts of your
    application without good cause is a security risk.

    The serializer is expected to return a bytestring.
    

## loads {doc}

    Reverse of dumps(), raise BadSignature if signature fails.

    The serializer is expected to accept a bytestring.
    

## Signer.sign_object {doc}

        Return URL-safe, hmac signed base64 compressed JSON string.

        If compress is True (not the default), check if compressing using zlib
        can save some space. Prepend a '.' to signify compression. This is
        included in the signature, to protect against zip bombs.

        The serializer is expected to return a bytestring.
        

## Signer.sign_object#assign:is_compressed {lead}
Flag for if it's been compressed or not.

## Signer.sign_object#if:compress/assign:compressed {lead}
Avoid zlib dependency unless compress is being used.

## Signer.unsign_object#assign:base64d {lead}
Signer.unsign() returns str but base64 and zlib compression operate
on bytes.

## Signer.unsign_object#if:decompress~1/assign:base64d {lead}
It's compressed; uncompress it first.

## TimestampSigner.unsign {doc}

        Retrieve original value and check it wasn't signed more
        than max_age seconds ago.
        

## TimestampSigner.unsign#if:max_age is not None/assign:age {lead}
Check timestamp is not older than max_age
