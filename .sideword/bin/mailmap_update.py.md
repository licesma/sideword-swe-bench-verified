---
style: plain
---

## <module> {doc}

A tool to help keep .mailmap up-to-date with the
current git authors.

See also bin/authors_update.py


## mailmap_update_path {lead}
put sympy on the path

## minimal {lead}
check git version

## git_command {lead}
read git authors

## dups {lead}
check for ambiguous emails

## <module>#assign:dups~2 {lead}
warn for nearly ambiguous email addresses

## <module>#assign:multi~2 {lead}
some may have been real dups, so disregard those
for which all email addresses were the same

## <module>#if:multi~2/call:print~1 {lead}
not fatal but make it red

## <module>#assign:dups~3 {lead}
warn for ambiguous names

## <module>#call:print~2 {lead~1}
TODO: Should we check for bad emails as well? Some people have empty email
addresses. The above check seems to catch people who get the name and email
backwards, so let's leave this alone for now.

## <module>#call:print~2 {lead~2}
if bad_emails:
    print()
    print(yellow(filldedent("""
        The following names do not appear to have valid
        emails. Entries should be added to .mailmap that
        use a proper email address. If there is no email
        address for a person, use "none@example.com".
        """)))
    for i in bad_emails:
        print("\t%s" % i)

## file {lead}
put entries in order -- this will help the user
to see if there are already existing entries for an author

## key#if:'#' in line {lead}
return lower case first address on line or
raise an error if not an entry

## short_entry {lead}
put long entries before short since if they match, the
short entries will be ignored. The ORDER MATTERS
so don't re-order the lines for a given address.
Other tidying up could be done but we won't do that here.

## <module>#for:k in who/if:len(who[k]) == 1/if:not line.strip()/continue {trail}
ignore blank lines

## <module>#if:out != lines or not blankline/with:codecs.open(os.path.realpath(os.path.join( __file__, os.path.pardir, os.path.pardir, ".mailmap")), "w", "utf-8") {lead}
write lines
