---
style: plain
---

## <module> {doc}
This is the locale selecting middleware that will look at accept headers

## LocaleMiddleware {doc}

    This is a very simple middleware that parses a request
    and decides what translation object to install in the current
    thread context. This allows pages to be dynamically
    translated to the language the user desires (if the language
    is available, of course).
    

## LocaleMiddleware.process_response#if:response.status_code == 404 and not language_from_path and i18n_patterns_used/if:path_valid or path_needs_slash/assign:language_url {lead}
Insert language after the script prefix and before the
rest of the URL
