---
style: sphinx
---

## <module> {doc}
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


## InventoryAdapter {doc}
Inventory adapter for environment

## InventoryAdapter.__init__#if:not hasattr(env, 'intersphinx_cache')/assign:self.env.intersphinx_cache {lead}
initial storage when fetching inventories before processing

## InventoryAdapter.cache {doc}
Intersphinx cache.

        - Key is the URI of the remote inventory
        - Element one is the key given in the Sphinx intersphinx_mapping
          configuration value
        - Element two is a time value for cache invalidation, a float
        - Element three is the loaded remote inventory, type Inventory
        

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
ref: https://github.com/psf/requests/issues/2155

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

## load_mappings#if:any(updated)/assign:named_vals {lead}
Duplicate values in different inventories will shadow each
other; which one will override which can vary between builds
since they are specified using an unordered dict.  To make
it more consistent, we sort the named inventories and then
add the unnamed inventories last.  This means that the
unnamed inventories will shadow the named ones but the named
ones can still be accessed when the name is specified.

## _create_element_from_result#if:'://' not in uri and node.get('refdoc')/assign:uri {lead}
get correct path in case of subdirectories

## _create_element_from_result#if:node.get('refexplicit')/call:newnode.append {lead}
use whatever title was given

## _create_element_from_result#if:node.get('refexplicit')/elif:dispname == '-' or (domain.name == 'std' and node['reftype'] == 'keyword')/assign:title {lead}
use whatever title was given, but strip prefix

## _create_element_from_result#if:node.get('refexplicit')/else/call:newnode.append {lead}
else use the given display name (used for :ref:)

## _resolve_reference_in_domain_by_target#for:objtype in objtypes/if:objtype not in inventory/continue {lead}
Continue if there's nothing of this kind in the inventory

## _resolve_reference_in_domain_by_target#for:objtype in objtypes/if:target in inventory[objtype]/assign:data {lead}
Case sensitive match, use it

## _resolve_reference_in_domain_by_target#for:objtype in objtypes/if:target in inventory[objtype]/elif:objtype == 'std:term'/assign:target_lower {lead}
Check for potential case insensitive matches for terms only

## _resolve_reference_in_domain_by_target#for:objtype in objtypes/if:target in inventory[objtype]/elif:objtype == 'std:term'/if:insensitive_matches/else/continue {lead}
No case insensitive match either, continue to the next candidate

## _resolve_reference_in_domain_by_target#for:objtype in objtypes/if:target in inventory[objtype]/else/continue {lead}
Could reach here if we're not a term but have a case insensitive match.
This is a fix for terms specifically, but potentially should apply to
other types.

## _resolve_reference_in_domain#if:domain.name == 'std' and 'cmdoption' in objtypes {lead}
we adjust the object types for backwards compatibility

## _resolve_reference_in_domain#if:domain.name == 'std' and 'cmdoption' in objtypes/call:objtypes.append {lead}
cmdoptions were stored as std:option until Sphinx 1.6

## _resolve_reference_in_domain#if:domain.name == 'py' and 'attribute' in objtypes/call:objtypes.append {lead}
properties are stored as py:method since Sphinx 2.1

## _resolve_reference_in_domain#assign:objtypes {lead}
the inventory contains domain:type as objtype

## _resolve_reference_in_domain#if:honor_disabled_refs {lead}
now that the objtypes list is complete we can remove the disabled ones

## _resolve_reference_in_domain#assign:res {lead}
without qualification

## _resolve_reference_in_domain#assign:full_qualified_name {lead}
try with qualification of the current scope instead

## _resolve_reference#assign:honor_disabled_refs {lead}
disabling should only be done if no inventory is given

## _resolve_reference#if:typ == 'any'/else/if:not domain_name/return {lead}
only objects in domains are in the inventory

## resolve_reference_in_inventory {doc}
Attempt to resolve a missing reference via intersphinx references.

    Resolution is tried in the given inventory with the target as is.

    Requires ``inventory_exists(env, inv_name)``.
    

## resolve_reference_any_inventory {doc}
Attempt to resolve a missing reference via intersphinx references.

    Resolution is tried with the target as is in any inventory.
    

## resolve_reference_detect_inventory {doc}
Attempt to resolve a missing reference via intersphinx references.

    Resolution is tried first with the target as is in any inventory.
    If this does not succeed, then the target is split by the first ``:``,
    to form ``inv_name:newtarget``. If ``inv_name`` is a named inventory, then resolution
    is tried in that inventory with the new target.
    

## resolve_reference_detect_inventory#assign:res {lead}
ordinary direct lookup, use data as is

## resolve_reference_detect_inventory#assign:target {lead}
try splitting the target into 'inv_name:target'

## missing_reference {doc}
Attempt to resolve a missing reference via intersphinx references.

## IntersphinxDispatcher {doc}
Custom dispatcher for external role.

    This enables :external:***:/:external+***: roles on parsing reST document.
    

## IntersphinxRole._re_inv_ref {lead}
group 1: just for the optionality of the inventory name
group 2: the inventory name (optional)
group 3: the domain:role or role part

## IntersphinxRole.get_inventory_and_name_suffix#assign:inv, suffix {lead}
either we have an explicit inventory name, i.e,
:external+inv:role:        or
:external+inv:domain:role:
or we look in all inventories, i.e.,
:external:role:            or
:external:domain:role:

## IntersphinxRole.get_role_name#if:len(names) == 1/assign:default_domain {lead}
role

## IntersphinxRole.get_role_name#if:len(names) == 1/elif:len(names) == 2/assign:domain {lead}
domain:role:

## IntersphinxRoleResolver {doc}
pending_xref node resolver for intersphinx role.

    This resolves pending_xref nodes generated by :intersphinx:***: role.
    

## install_dispatcher {doc}
Enable IntersphinxDispatcher.

    .. note:: The installed dispatcher will be uninstalled on disabling sphinx_domain
              automatically.
    

## normalize_intersphinx_mapping#for:key, value in config.intersphinx_mapping.copy().items()/try/if:isinstance(value, (list, tuple))/assign:name, (uri, inv) {lead}
new format

## normalize_intersphinx_mapping#for:key, value in config.intersphinx_mapping.copy().items()/try/if:isinstance(value, (list, tuple))/else/assign:name, uri, inv {lead}
old format, no name
xref RemovedInSphinx80Warning

## inspect_main {doc}
Debug functionality to print out an inventory
