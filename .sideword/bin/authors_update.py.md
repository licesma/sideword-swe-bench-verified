---
style: plain
---

## <module> {doc}

A tool to generate AUTHORS. We started tracking authors before moving
to git, so we have to do some manual rearrangement of the git history
authors in order to get the order in AUTHORS. bin/mailmap_update.py
should be run before committing the results.


## mailmap_update_path {lead}
put sympy on the path

## minimal {lead}
check git version

## move#assert:who == author_name(x) {lead}
this will fail if the .mailmap is not right

## git_command {lead}
find who git knows ahout

## <module>#assign:git_people~2 {lead}
remove duplicates, keeping the original order

## <module>#try {lead}
Do the few changes necessary in order to reproduce AUTHORS:

## <module>#try/assert:'Kirill Smelkov' == author_name(git_people.pop(12) ) {lead}
this will fail if the .mailmap is not right

## <module>#try/assert:'Sergey B Kirpichev' == author_name(git_people.pop(226) ) {lead}
this will fail if the .mailmap is not right

## header {lead}
define new lines for the file

## old_lines {lead}
compare to old lines and stop if no changes were made

## new_authors {lead}
check for new additions

## <module>#with:codecs.open(os.path.realpath(os.path.join( __file__, os.path.pardir, os.path.pardir, "AUTHORS")), "w", "utf-8") {lead}
write the new file

## <module>#if:new_authors {lead}
warn about additions

## <module>#call:run/arg:['git', 'diff']/item:'git' {trail}
Show the changes
