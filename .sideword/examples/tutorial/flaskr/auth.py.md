---
style: plain
---

## login_required {doc}
View decorator that redirects anonymous users to the login page.

## load_logged_in_user {doc}
If a user id is stored in the session, load the user object from
    the database into ``g.user``.

## register {doc}
Register a new user.

    Validates that the username is not already taken. Hashes the
    password for security.
    

## register#if:request.method == "POST"/if:error is None/try/except:db.IntegrityError/assign:error {lead}
The username was already taken, which caused the
commit to fail. Show a validation error.

## register#if:request.method == "POST"/if:error is None/try/else/return {lead}
Success, go to the login page.

## login {doc}
Log in a registered user by adding the user id to the session.

## login#if:request.method == "POST"/if:error is None/call:session.clear {lead}
store the user id in a new session and return to the index

## logout {doc}
Clear the current session, including the stored user id.
