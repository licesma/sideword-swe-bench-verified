---
style: plain
---

## PrefixNode.handle_token {doc}

        Class method to parse prefix node and return a Node.
        

## PrefixNode.handle_token#assign:tokens {lead}
token.split_contents() isn't useful here because tags using this method don't accept variable as arguments

## get_static_prefix {doc}

    Populates a template variable with the static prefix,
    ``settings.STATIC_URL``.

    Usage::

        {% get_static_prefix [as varname] %}

    Examples::

        {% get_static_prefix %}
        {% get_static_prefix as static_prefix %}
    

## get_media_prefix {doc}

    Populates a template variable with the media prefix,
    ``settings.MEDIA_URL``.

    Usage::

        {% get_media_prefix [as varname] %}

    Examples::

        {% get_media_prefix %}
        {% get_media_prefix as media_prefix %}
    

## StaticNode.handle_token {doc}

        Class method to parse prefix node and return a Node.
        

## do_static {doc}

    Joins the given path with the STATIC_URL setting.

    Usage::

        {% static path [as varname] %}

    Examples::

        {% static "myapp/css/base.css" %}
        {% static variable_with_path %}
        {% static "myapp/css/base.css" as admin_base_css %}
        {% static variable_with_path as varname %}
    

## static {doc}

    Given a relative path to a static asset, return the absolute path to the
    asset.
    
