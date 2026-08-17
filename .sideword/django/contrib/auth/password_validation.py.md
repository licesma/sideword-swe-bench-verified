---
style: plain
---

## validate_password {doc}

    Validate whether the password meets all validator requirements.

    If the password is valid, return ``None``.
    If the password is invalid, raise ValidationError with all error messages.
    

## password_changed {doc}

    Inform all validators that have implemented a password_changed() method
    that the password has been changed.
    

## password_validators_help_texts {doc}

    Return a list of all help texts of all configured validators.
    

## _password_validators_help_text_html {doc}

    Return an HTML string with all help texts of all configured validators
    in an <ul>.
    

## MinimumLengthValidator {doc}

    Validate whether the password is of a minimum length.
    

## UserAttributeSimilarityValidator {doc}

    Validate whether the password is sufficiently different from the user's
    attributes.

    If no specific attributes are provided, look at a sensible list of
    defaults. Attributes that don't exist are ignored. Comparison is made to
    not only the full attribute value, but also its components, so that, for
    example, a password is validated against either part of an email address,
    as well as the full address.
    

## CommonPasswordValidator {doc}

    Validate whether the password is a common password.

    The password is rejected if it occurs in a provided list of passwords,
    which may be gzipped. The list Django ships with contains 20000 common
    passwords (lowercased and deduplicated), created by Royce Williams:
    https://gist.github.com/roycewilliams/281ce539915a947a23db17137d91aeb7
    The password list must be lowercased to match the comparison in validate().
    

## NumericPasswordValidator {doc}

    Validate whether the password is alphanumeric.
    
