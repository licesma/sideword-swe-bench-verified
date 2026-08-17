---
style: plain
---

## _unicode_ci_compare {doc}

    Perform case-insensitive comparison of two identifiers, using the
    recommended algorithm from Unicode Technical Report 36, section
    2.11.2(B)(2).
    

## UserCreationForm {doc}

    A form that creates a user, with no privileges, from the given username and
    password.
    

## UserCreationForm._post_clean#assign:password {lead}
Validate the password after self.instance is updated with form data
by super().

## AuthenticationForm {doc}

    Base class for authenticating users. Extend this to get a form that accepts
    username/password logins.
    

## AuthenticationForm.__init__ {doc}

        The 'request' parameter is set for custom auth use by subclasses.
        The form data comes in via the standard 'data' kwarg.
        

## AuthenticationForm.username_field {lead}
Set the max length and label for the "username" field.

## AuthenticationForm.confirm_login_allowed {doc}

        Controls whether the given User may log in. This is a policy setting,
        independent of end-user authentication. This default behavior is to
        allow login by active users, and reject login by inactive users.

        If the given user cannot log in, this method should raise a
        ``ValidationError``.

        If the given user may log in, this method should return None.
        

## PasswordResetForm.send_mail {doc}

        Send a django.core.mail.EmailMultiAlternatives to `to_email`.
        

## PasswordResetForm.send_mail#assign:subject~2 {lead}
Email subject *must not* contain newlines

## PasswordResetForm.get_users {doc}
Given an email, return matching user(s) who should receive a reset.

        This allows subclasses to more easily customize the default policies
        that prevent inactive users and users with unusable passwords from
        resetting their password.
        

## PasswordResetForm.save {doc}

        Generate a one-use only link for resetting password and send it to the
        user.
        

## SetPasswordForm {doc}

    A form that lets a user change set their password without entering the old
    password
    

## PasswordChangeForm {doc}

    A form that lets a user change their password by entering their old
    password.
    

## PasswordChangeForm.clean_old_password {doc}

        Validate that the old_password field is correct.
        

## AdminPasswordChangeForm {doc}

    A form used to change the password of a user in the admin interface.
    

## AdminPasswordChangeForm.save {doc}
Save the new password.
