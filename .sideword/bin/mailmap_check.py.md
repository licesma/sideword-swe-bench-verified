---
style: plain
---

## <module> {doc}

A tool to generate AUTHORS. We started tracking authors before moving to git,
so we have to do some manual rearrangement of the git history authors in order
to get the order in AUTHORS. bin/mailmap_check.py should be run before
committing the results.

See here for instructions on using this script:
https://github.com/sympy/sympy/wiki/Development-workflow#update-mailmap


## <module>#call:sys.path.insert {lead}
put sympy on the path

## main#try {lead}
find who git knows ahout

## main.key#if:'#' in line {lead}
return lower case first address on line or
raise an error if not an entry

## main#for:person in git_people_skip {lead}

Here we use the git people with the most recent commit skipped. This
means we don't need to add .mailmap entries for the temporary merge
commit created in CI on a PR.


## main#assign:lines_authors {lead}
Check if changes to AUTHORS file are also needed

Here we don't skip the last commit. We need authors from the most recent
commit if the AUTHORS file was updated.

## main#assign:authors_changed {lead}
Actually update the AUTHORS file (if --update-authors was passed)

## update_authors_file#if:update_yesno {lead}
Actually write changes to the file?

## update_authors_file#assign:new_authors {lead}
check for new additions

## check_git_version#assign:minimal {lead}
check git version

## get_authors_from_git#if:skip_last/call:git_command.append {lead}
Skip the most recent commit. Used to ignore the merge commit created
when this script runs in CI. We use HEAD^2 rather than HEAD^1 to
select the parent commit that is part of the PR rather than the
parent commit that was the previous tip of master.

## get_authors_from_git#assign:git_people~2 {lead}
remove duplicates, keeping the original order

## get_authors_from_git.move {lead}
Do the few changes necessary in order to reproduce AUTHORS:

## get_authors_from_git.move#assert:who == author_name(x) {lead}
this will fail if the .mailmap is not right

## get_authors_from_git#assert:'Kirill Smelkov' == author_name(git_people.pop(12) ) {lead}
this will fail if the .mailmap is not right

## get_authors_from_git#assert:'Sergey B Kirpichev' == author_name(git_people.pop(226) ) {lead}
this will fail if the .mailmap is not right

## make_authors_file_lines#assign:header {lead}
define new lines for the file
