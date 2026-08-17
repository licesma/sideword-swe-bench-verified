---
style: plain
---

## FlatpageNode.render#if:self.starts_with {lead}
If a prefix was specified, add a filter

## FlatpageNode.render#if:self.user {lead}
If the provided user is not authenticated, or no user
was provided, filter the list to only public flatpages.

## get_flatpages {doc}

    Retrieves all flatpage objects available for the current site and
    visible to the specific user (or visible to all users if no user is
    specified). Populates the template context with them in a variable
    whose name is defined by the ``as`` clause.

    An optional ``for`` clause can be used to control the user whose
    permissions are to be used in determining which flatpages are visible.

    An optional argument, ``starts_with``, can be applied to limit the
    returned flatpages to those beginning with a particular base URL.
    This argument can be passed as a variable or a string, as it resolves
    from the template context.

    Syntax::

        {% get_flatpages ['url_starts_with'] [for user] as context_name %}

    Example usage::

        {% get_flatpages as flatpages %}
        {% get_flatpages for someuser as flatpages %}
        {% get_flatpages '/about/' as about_pages %}
        {% get_flatpages prefix as about_pages %}
        {% get_flatpages '/about/' for someuser as about_pages %}
    

## get_flatpages#if:len(bits) >= 3 and len(bits) <= 6 {lead}
Must have at 3-6 bits in the tag

## get_flatpages#if:len(bits) >= 3 and len(bits) <= 6/if:len(bits) % 2 == 0 {lead}
If there's an even number of bits, there's no prefix

## get_flatpages#if:len(bits) >= 3 and len(bits) <= 6/if:bits[-2] != 'as' {lead}
The very last bit must be the context name

## get_flatpages#if:len(bits) >= 3 and len(bits) <= 6/if:len(bits) >= 5 {lead}
If there are 5 or 6 bits, there is a user defined
