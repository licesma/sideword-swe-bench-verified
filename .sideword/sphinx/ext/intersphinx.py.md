---
style: sphinx
---

## <module> {doc}

    sphinx.ext.intersphinx
    ~~~~~~~~~~~~~~~~~~~~~~

    Insert links to objects documented in remote Sphinx documentation.

    This works as follows:

    * Each Sphinx HTML build creates a file named "objects.inv" that contains a
      mapping from object names to URIs relative to the HTML set's root.

    * Projects using the Intersphinx extension can specify links to such mapping
      files in the `intersphinx_mapping` config value.  The mapping will then be
      used to resolve otherwise missing references to objects into links to the
      other documentation.

    * By default, the mapping file is assumed to be at the same location as the
      rest of the documentation; however, the location of the mapping file can
      also be specified individually, e.g. if the docs should be buildable
      without Internet access.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## InventoryAdapter {doc}
Inventory adapter for environment

## _strip_basic_auth {doc}
Returns *url* with basic auth credentials removed. Also returns the
    basic auth username and password if they're present in *url*.

    E.g.: https://user:pass@example.com => https://example.com

    *url* need not include basic auth credentials.

    :param url: url which may or may not contain basic auth credentials
    :type url: ``str``

    :return: *url* with any basic auth creds removed
    :rtype: ``str``
    

## _strip_basic_auth#if:'@' in frags[1] {lead}
swap out "user[:pass]@hostname" for "hostname"

## _read_from_url {doc}
Reads data from *url* with an HTTP *GET*.

    This function supports fetching from resources which use basic HTTP auth as
    laid out by RFC1738 § 3.1. See § 5 for grammar definitions for URLs.

    .. seealso:

       https://www.ietf.org/rfc/rfc1738.txt

    :param url: URL of an HTTP resource
    :type url: ``str``

    :return: data read from resource described by *url*
    :rtype: ``file``-like object
    

## _read_from_url#assign:r.raw.read {lead}
decode content-body based on the header.
ref: https://github.com/kennethreitz/requests/issues/2155

## _get_safe_url {doc}
Gets version of *url* with basic auth passwords obscured. This function
    returns results suitable for printing and logging.

    E.g.: https://user:12345@example.com => https://user@example.com

    :param url: a url
    :type url: ``str``

    :return: *url* with password removed
    :rtype: ``str``
    

## fetch_inventory {doc}
Fetch, parse and return an intersphinx inventory file.

## fetch_inventory#assign:localuri {lead}
both *uri* (base URI of the links to generate) and *inv* (actual
location of the inventory file) can be local or remote URIs

## fetch_inventory#if:not localuri/assign:uri {lead}
case: inv URI points to remote resource; strip any existing auth

## fetch_inventory_group#try/for:inv in invs/if:'://' not in inv or uri not in cache or cache[uri][1] < cache_time {lead}
decide whether the inventory must be read: always read local
files; remote ones only if the cache time is expired

## load_mappings {doc}
Load all intersphinx mappings into the environment.

## load_mappings#if:any(updated)/assign:cached_vals {lead}
Duplicate values in different inventories will shadow each
other; which one will override which can vary between builds
since they are specified using an unordered dict.  To make
it more consistent, we sort the named inventories and then
add the unnamed inventories last.  This means that the
unnamed inventories will shadow the named ones but the named
ones can still be accessed when the name is specified.

## missing_reference {doc}
Attempt to resolve a missing reference via intersphinx references.

## missing_reference#if:node['reftype'] == 'any'/assign:objtypes {lead}
we search anything!

## missing_reference#if:node['reftype'] == 'any'/else/if:not domain/return {lead}
only objects in domains are in the inventory

## missing_reference#if:'std:cmdoption' in objtypes/call:objtypes.append {lead}
until Sphinx-1.6, cmdoptions are stored as std:option

## missing_reference#if:'py:attribute' in objtypes/call:objtypes.append {lead}
Since Sphinx-2.1, properties are stored as py:method

## missing_reference#if:':' in target/assign:setname, newtarget {lead}
first part may be the foreign doc set name

## missing_reference#for:inventory, target in to_try/for:objtype in objtypes/if:'://' not in uri and node.get('refdoc')/assign:uri {lead}
get correct path in case of subdirectories

## missing_reference#for:inventory, target in to_try/for:objtype in objtypes/if:node.get('refexplicit')/call:newnode.append {lead}
use whatever title was given

## missing_reference#for:inventory, target in to_try/for:objtype in objtypes/if:node.get('refexplicit')/elif:dispname == '-' or (domain == 'std' and node['reftype'] == 'keyword')/assign:title {lead}
use whatever title was given, but strip prefix

## missing_reference#for:inventory, target in to_try/for:objtype in objtypes/if:node.get('refexplicit')/else/call:newnode.append {lead}
else use the given display name (used for :ref:)

## missing_reference#if:in_set is not None and not node.get('refexplicit', True) {lead}
at least get rid of the ':' in the target if no explicit title given

## normalize_intersphinx_mapping#for:key, value in config.intersphinx_mapping.copy().items()/try/if:isinstance(value, (list, tuple))/assign:name, (uri, inv) {lead}
new format

## normalize_intersphinx_mapping#for:key, value in config.intersphinx_mapping.copy().items()/try/if:isinstance(value, (list, tuple))/else/assign:name, uri, inv {lead}
old format, no name

## inspect_main {doc}
Debug functionality to print out an inventory
