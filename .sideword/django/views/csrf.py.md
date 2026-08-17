---
style: plain
---

## CSRF_FAILURE_TEMPLATE {lead~1}
We include the template inline since we need to be able to reliably display
this error message, especially for the sake of developers, and there isn't any
other way of making it available independent of what is in the settings file.

## CSRF_FAILURE_TEMPLATE {lead~2}
Only the text appearing with DEBUG=False is translated. Normal translation
tags cannot be used with this inline templates as makemessages would not be
able to discover the strings.

## csrf_failure {doc}

    Default view used when request fails CSRF protection
    

## csrf_failure#try/except:TemplateDoesNotExist/if:template_name == CSRF_FAILURE_TEMPLATE_NAME/assign:t {lead}
If the default template doesn't exist, use the string template.

## csrf_failure#try/except:TemplateDoesNotExist/if:template_name == CSRF_FAILURE_TEMPLATE_NAME/else/raise {lead}
Raise if a developer-specified template doesn't exist.
