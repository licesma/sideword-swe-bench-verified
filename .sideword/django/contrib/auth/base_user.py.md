---
style: plain
---

## <module> {doc}

This module allows importing AbstractBaseUser even when django.contrib.auth is
not in INSTALLED_APPS.


## BaseUserManager.normalize_email {doc}

        Normalize the email address by lowercasing the domain part of it.
        

## BaseUserManager.make_random_password {doc}

        Generate a random password with the given length and given
        allowed_chars. The default value of allowed_chars does not have "I" or
        "O" or letters and digits that look similar -- just to avoid confusion.
        

## AbstractBaseUser._password {lead}
Stores the raw password if set_password() is called so that it can
be passed to password_changed() after the model is saved.

## AbstractBaseUser.get_username {doc}
Return the username for this User.

## AbstractBaseUser.is_anonymous {doc}

        Always return False. This is a way of comparing User objects to
        anonymous users.
        

## AbstractBaseUser.is_authenticated {doc}

        Always return True. This is a way to tell if the user has been
        authenticated in templates.
        

## AbstractBaseUser.check_password {doc}

        Return a boolean of whether the raw_password was correct. Handles
        hashing formats behind the scenes.
        

## AbstractBaseUser.check_password.setter#assign:self._password {lead}
Password hash upgrades shouldn't be considered password changes.

## AbstractBaseUser.set_unusable_password#assign:self.password {lead}
Set a value that will never be a valid hash

## AbstractBaseUser.has_usable_password {doc}

        Return False if set_unusable_password() has been called for this user.
        

## AbstractBaseUser.get_session_auth_hash {doc}

        Return an HMAC of the password field.
        
