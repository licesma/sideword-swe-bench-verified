---
style: plain
---

## ReadOnlyPasswordHashField.bound_data#return {lead}
Always return initial because the widget doesn't
render an input field.

## UserCreationForm {doc}

    A form that creates a user, with no privileges, from the given username and
    password.
    

## UserChangeForm.clean_password#return {lead}
Regardless of what the user provides, return the initial value.
This is done here, rather than on the field, because the
field does not have access to the initial value

## AuthenticationForm {doc}

    Base class for authenticating users. Extend this to get a form that accepts
    username/password logins.
    

## AuthenticationForm.__init__ {doc}

        The 'request' parameter is set for custom auth use by subclasses.
        The form data comes in via the standard 'data' kwarg.
        

## AuthenticationForm.__init__#assign:UserModel {lead}
Set the label for the "username" field.

## AuthenticationForm.confirm_login_allowed {doc}

        Controls whether the given User may log in. This is a policy setting,
        independent of end-user authentication. This default behavior is to
        allow login by active users, and reject login by inactive users.

        If the given user cannot log in, this method should raise a
        ``forms.ValidationError``.

        If the given user may log in, this method should return None.
        

## PasswordResetForm.send_mail {doc}

        Sends a django.core.mail.EmailMultiAlternatives to `to_email`.
        

## PasswordResetForm.send_mail#assign:subject~2 {lead}
Email subject *must not* contain newlines

## PasswordResetForm.get_users {doc}
Given an email, return matching user(s) who should receive a reset.

        This allows subclasses to more easily customize the default policies
        that prevent inactive users and users with unusable passwords from
        resetting their password.
        

## PasswordResetForm.save {doc}

        Generates a one-use only link for resetting password and sends to the
        user.
        

## SetPasswordForm {doc}

    A form that lets a user change set their password without entering the old
    password
    

## PasswordChangeForm {doc}

    A form that lets a user change their password by entering their old
    password.
    

## PasswordChangeForm.clean_old_password {doc}

        Validates that the old_password field is correct.
        

## AdminPasswordChangeForm {doc}

    A form used to change the password of a user in the admin interface.
    

## AdminPasswordChangeForm.save {doc}

        Saves the new password.
        
