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

## shortcut#try~3 {lead}
Otherwise, we need to introspect the object's relationships for a
relation to the Site object

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many/if:field.remote_field.model is Site {lead}
Look for a many-to-many relationship to Site.

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many/if:field.remote_field.model is Site/if:object_domain and site_qs.filter(domain=object_domain).exists()/break {lead}
The current site's domain matches a site attached to the
object.

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many/if:field.remote_field.model is Site/assign:site {lead}
Caveat: In the case of multiple related Sites, this just
selects the *first* one, which is arbitrary.

## shortcut#if:apps.is_installed('django.contrib.sites')/for:field in opts.many_to_many/else/for:field in obj._meta.fields {lead}
No many-to-many relationship to Site found. Look for a
many-to-one relationship to Site.

## shortcut#if:object_domain is not None {lead}
If all that malarkey found an object domain, use it. Otherwise, fall back
to whatever get_absolute_url() returned.
