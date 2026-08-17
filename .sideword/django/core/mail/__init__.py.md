---
style: plain
---

## <module> {doc}

Tools for sending email.


## <module>#import:django.core.mail.message {lead}
Imported for backwards compatibility and for the sake
of a cleaner namespace. These symbols used to be in
django/core/mail.py before the introduction of email
backends and the subsequent reorganization (See #10355)

## get_connection {doc}
Load an email backend and return an instance of it.

    If backend is None (default) settings.EMAIL_BACKEND is used.

    Both fail_silently and other keyword arguments are used in the
    constructor of the backend.
    

## send_mail {doc}

    Easy wrapper for sending a single message to a recipient list. All members
    of the recipient list will see the other recipients in the 'To' field.

    If auth_user is None, the EMAIL_HOST_USER setting is used.
    If auth_password is None, the EMAIL_HOST_PASSWORD setting is used.

    Note: The API for this method is frozen. New code wanting to extend the
    functionality should use the EmailMessage class directly.
    

## send_mass_mail {doc}

    Given a datatuple of (subject, message, from_email, recipient_list), sends
    each message to each recipient list. Returns the number of emails sent.

    If from_email is None, the DEFAULT_FROM_EMAIL setting is used.
    If auth_user and auth_password are set, they're used to log in.
    If auth_user is None, the EMAIL_HOST_USER setting is used.
    If auth_password is None, the EMAIL_HOST_PASSWORD setting is used.

    Note: The API for this method is frozen. New code wanting to extend the
    functionality should use the EmailMessage class directly.
    

## mail_admins {doc}
Sends a message to the admins, as defined by the ADMINS setting.

## mail_managers {doc}
Sends a message to the managers, as defined by the MANAGERS setting.
