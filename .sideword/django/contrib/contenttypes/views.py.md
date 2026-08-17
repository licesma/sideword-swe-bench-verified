---
style: plain
---

## shortcut {doc}

    Redirect to an object's page based on a content-type ID and an object ID.
    

## shortcut#try~1 {lead}
Look up the object, making sure it's got a get_absolute_url() function.

## shortcut#if:absurl.startswith(('http://', 'https://', '//')) {lead~1}
Try to figure out the object's domain, so we can do a cross-site redirect
if necessary.

## shortcut#if:absurl.startswith(('http://', 'https://', '//')) {lead~2}
If the object actually defines a domain, we're done.

## shortcut#assign:object_domain {lead}
Otherwise, we need to introspect the object's relationships for a
relation to the Site object

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many {lead}
First, look for an many-to-many relationship to Site.

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many/if:field.remote_field.model is Site/try/assign:object_domain {lead}
Caveat: In the case of multiple related Sites, this just
selects the *first* one, which is arbitrary.

## shortcut#if:apps.is_installed('django.contrib.sites')/if:object_domain is None~1 {lead}
Next, look for a many-to-one relationship to Site.

## shortcut#if:apps.is_installed('django.contrib.sites')/if:object_domain is None~2 {lead}
Fall back to the current site (if possible).

## shortcut#if:apps.is_installed('django.contrib.sites')/else/assign:object_domain {lead}
Fall back to the current request's site.

## shortcut#if:object_domain is not None {lead}
If all that malarkey found an object domain, use it. Otherwise, fall back
to whatever get_absolute_url() returned.
