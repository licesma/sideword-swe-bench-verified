---
style: plain
---

## PasswordResetTokenGenerator {doc}

    Strategy object used to generate and check tokens for the password
    reset mechanism.
    

## PasswordResetTokenGenerator.make_token {doc}

        Return a token that can be used once to do a password reset
        for the given user.
        

## PasswordResetTokenGenerator.check_token {doc}

        Check that a password reset token is correct for a given user.
        

## PasswordResetTokenGenerator.check_token#try~1 {lead}
Parse the token

## PasswordResetTokenGenerator.check_token#if:not constant_time_compare(self._make_token_with_timestamp(user, ts), token) {lead}
Check that the timestamp/uid has not been tampered with

## PasswordResetTokenGenerator.check_token#if:(self._num_seconds(self._now()) - ts) > settings.PASSWORD_RESET_TIMEOUT {lead}
Check the timestamp is within limit.

## PasswordResetTokenGenerator._make_token_with_timestamp#assign:ts_b36 {lead}
timestamp is number of seconds since 2001-1-1. Converted to base 36,
this gives us a 6 digit string until about 2069.

## PasswordResetTokenGenerator._make_token_with_timestamp#assign:hash_string {trail}
Limit to shorten the URL.

## PasswordResetTokenGenerator._make_hash_value {doc}

        Hash the user's primary key, email (if available), and some user state
        that's sure to change after a password reset to produce a token that is
        invalidated when it's used:
        1. The password field will change upon a password reset (even if the
           same password is chosen, due to password salting).
        2. The last_login field will usually be updated very shortly after
           a password reset.
        Failing those things, settings.PASSWORD_RESET_TIMEOUT eventually
        invalidates the token.

        Running this data through salted_hmac() prevents password cracking
        attempts using the reset token, provided the secret isn't compromised.
        

## PasswordResetTokenGenerator._make_hash_value#assign:login_timestamp {lead}
Truncate microseconds so that tokens are consistent even if the
database doesn't support microseconds.

## PasswordResetTokenGenerator._now#return {lead}
Used for mocking in tests
