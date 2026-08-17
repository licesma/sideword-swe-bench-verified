---
style: plain
---

## update_last_login {doc}

    A signal receiver which updates the last_login date for
    the user logging in.
    

## Permission {doc}

    The permissions system provides a way to assign permissions to specific
    users and groups of users.

    The permission system is used by the Django admin site, but may also be
    useful in your own code. The Django admin site uses permissions as follows:

        - The "add" permission limits the user's ability to view the "add" form
          and add an object.
        - The "change" permission limits a user's ability to view the change
          list, view the "change" form and change an object.
        - The "delete" permission limits the ability to delete an object.

    Permissions are set globally per type of object, not per specific object
    instance. It is possible to say "Mary may change news stories," but it's
    not currently possible to say "Mary may change news stories, but only the
    ones she created herself" or "Mary may only change news stories that have a
    certain status or publication date."

    Three basic permissions -- add, change and delete -- are automatically
    created for each Django model.
    

## GroupManager {doc}

    The manager for the auth's Group model.
    

## Group {doc}

    Groups are a generic way of categorizing users to apply permissions, or
    some other label, to those users. A user can belong to any number of
    groups.

    A user in a group automatically has all the permissions granted to that
    group. For example, if the group Site editors has the permission
    can_edit_home_page, any user in that group will have that permission.

    Beyond permissions, groups are a convenient way to categorize users to
    apply some label, or extended functionality, to them. For example, you
    could create a group 'Special users', and you could write code that would
    do special things to those users -- such as giving them access to a
    members-only portion of your site, or sending them members-only email
    messages.
    

## UserManager._create_user {doc}

        Creates and saves a User with the given username, email and password.
        

## _user_get_all_permissions {lead}
A few helper functions for common logic between User and AnonymousUser.

## _user_has_perm {doc}

    A backend can raise `PermissionDenied` to short-circuit permission checking.
    

## _user_has_module_perms {doc}

    A backend can raise `PermissionDenied` to short-circuit permission checking.
    

## PermissionsMixin {doc}

    A mixin class that adds the fields and methods necessary to support
    Django's Group and Permission model using the ModelBackend.
    

## PermissionsMixin.get_group_permissions {doc}

        Returns a list of permission strings that this user has through their
        groups. This method queries all available auth backends. If an object
        is passed in, only permissions matching this object are returned.
        

## PermissionsMixin.has_perm {doc}

        Returns True if the user has the specified permission. This method
        queries all available auth backends, but returns immediately if any
        backend returns True. Thus, a user who has permission from a single
        auth backend is assumed to have permission in general. If an object is
        provided, permissions for this specific object are checked.
        

## PermissionsMixin.has_perm#if:self.is_active and self.is_superuser {lead}
Active superusers have all permissions.

## PermissionsMixin.has_perm#return {lead}
Otherwise we need to check the backends.

## PermissionsMixin.has_perms {doc}

        Returns True if the user has each of the specified permissions. If
        object is passed, it checks if the user has all required perms for this
        object.
        

## PermissionsMixin.has_module_perms {doc}

        Returns True if the user has any permissions in the given app label.
        Uses pretty much the same logic as has_perm, above.
        

## PermissionsMixin.has_module_perms#if:self.is_active and self.is_superuser {lead}
Active superusers have all permissions.

## AbstractUser {doc}

    An abstract base class implementing a fully featured User model with
    admin-compliant permissions.

    Username and password are required. Other fields are optional.
    

## AbstractUser.get_full_name {doc}

        Returns the first_name plus the last_name, with a space in between.
        

## AbstractUser.get_short_name {doc}
Returns the short name for the user.

## AbstractUser.email_user {doc}

        Sends an email to this User.
        

## User {doc}

    Users within the Django authentication system are represented by this
    model.

    Username, password and email are required. Other fields are optional.
    

## AnonymousUser.__hash__#return {trail}
instances always return the same hash value
