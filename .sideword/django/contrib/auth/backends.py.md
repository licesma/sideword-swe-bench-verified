---
style: plain
---

## ModelBackend {doc}

    Authenticates against settings.AUTH_USER_MODEL.
    

## ModelBackend.authenticate#try/except:UserModel.DoesNotExist/call:UserModel().set_password {lead}
Run the default password hasher once to reduce the timing
difference between an existing and a nonexistent user (#20760).

## ModelBackend.user_can_authenticate {doc}

        Reject users with is_active=False. Custom user models that don't have
        that attribute are allowed.
        

## ModelBackend._get_permissions {doc}

        Return the permissions of `user_obj` from `from_name`. `from_name` can
        be either "group" or "user" to return permissions from
        `_get_group_permissions` or `_get_user_permissions` respectively.
        

## ModelBackend.get_user_permissions {doc}

        Return a set of permission strings the user `user_obj` has from their
        `user_permissions`.
        

## ModelBackend.get_group_permissions {doc}

        Return a set of permission strings the user `user_obj` has from the
        groups they belong.
        

## ModelBackend.has_module_perms {doc}

        Return True if user_obj has any permissions in the given app_label.
        

## ModelBackend.with_perm {doc}

        Return users that have permission "perm". By default, filter out
        inactive users and include superusers.
        

## RemoteUserBackend {doc}

    This backend is to be used in conjunction with the ``RemoteUserMiddleware``
    found in the middleware module of this package, and is used when the server
    is handling authentication outside of Django.

    By default, the ``authenticate`` method creates ``User`` objects for
    usernames that don't already exist in the database.  Subclasses can disable
    this behavior by setting the ``create_unknown_user`` attribute to
    ``False``.
    

## RemoteUserBackend.create_unknown_user {lead}
Create a User object if not already in the database?

## RemoteUserBackend.authenticate {doc}

        The username passed as ``remote_user`` is considered trusted. Return
        the ``User`` object with the given username. Create a new ``User``
        object if ``create_unknown_user`` is ``True``.

        Return None if ``create_unknown_user`` is ``False`` and a ``User``
        object with the given username is not found in the database.
        

## RemoteUserBackend.authenticate#if:self.create_unknown_user {lead}
Note that this could be accomplished in one try-except clause, but
instead we use get_or_create when creating unknown users since it has
built-in safeguards for multiple threads.

## RemoteUserBackend.clean_username {doc}

        Perform any cleaning on the "username" prior to using it to get or
        create the user object.  Return the cleaned username.

        By default, return the username unchanged.
        

## RemoteUserBackend.configure_user {doc}

        Configure a user after creation and return the updated user.

        By default, return the user unmodified.
        
