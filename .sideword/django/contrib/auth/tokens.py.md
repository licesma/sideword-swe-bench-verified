---
style: plain
---

## PasswordResetTokenGenerator {doc}

    Strategy object used to generate and check tokens for the password
    reset mechanism.
    

## PasswordResetTokenGenerator.make_token {doc}

        Returns a token that can be used once to do a password reset
        for the given user.
        

## PasswordResetTokenGenerator.check_token {doc}

        Check that a password reset token is correct for a given user.
        

## PasswordResetTokenGenerator.check_token#try~1 {lead}
Parse the token

## PasswordResetTokenGenerator.check_token#if:not constant_time_compare(self._make_token_with_timestamp(user, ts), token) {lead}
Check that the timestamp/uid has not been tampered with

## PasswordResetTokenGenerator.check_token#if:(self._num_days(self._today()) - ts) > settings.PASSWORD_RESET_TIMEOUT_DAYS {lead}
Check the timestamp is within limit

## PasswordResetTokenGenerator._make_token_with_timestamp#assign:ts_b36 {lead}
timestamp is number of days since 2001-1-1.  Converted to
base 36, this gives us a 3 digit string until about 2121

## PasswordResetTokenGenerator._make_token_with_timestamp#assign:hash {lead}
By hashing on the internal state of the user and using state
that is sure to change (the password salt will change as soon as
the password is set, at least for current Django auth, and
last_login will also change), we produce a hash that will be
invalid as soon as it is used.
We limit the hash to 20 chars to keep URL short

## PasswordResetTokenGenerator._make_hash_value#assign:login_timestamp {lead}
Ensure results are consistent across DB backends

## PasswordResetTokenGenerator._today#return {lead}
Used for mocking in tests
