---
style: plain
---

## <module> {doc}

This script generates an html table of contributors, with names and avatars.
The list is generated from scikit-learn's teams on GitHub, plus a small number
of hard-coded contributors.

The table should be updated for each new inclusion in the teams.
Generating the table requires admin rights.


## group_iterable {doc}
Group iterable into lines

## get_contributors {doc}
Get the list of contributor profiles. Require admin rights.

## get_contributors#assign:core_devs~1 {lead}
get members of scikit-learn core-dev on GitHub

## get_contributors#for:page in [1, 2]~1 {trail}
30 per page

## get_contributors#assign:members~1 {lead}
get members of scikit-learn on GitHub

## get_contributors#for:page in [1, 2]~2 {trail}
30 per page

## get_contributors#assign:core_devs~2 {lead}
keep only the logins

## get_contributors#call:members.extend~1 {lead}
add missing contributors with GitHub accounts

## get_contributors#call:members.extend~2 {lead}
add missing contributors without GitHub accounts

## get_contributors#call:members.remove~1 {lead}
remove CI bots

## get_contributors#assign:core_devs~3 {lead}
remove duplicate, and get the difference of the two sets

## get_contributors#assign:core_devs~4 {lead}
get profiles from GitHub

## get_contributors#assign:core_devs~5 {lead}
sort by last name

## get_profile {doc}
Get the GitHub profile from login

## get_profile#assign:missing_names {lead}
fix missing names

## key {doc}
Get the last name in lower case
