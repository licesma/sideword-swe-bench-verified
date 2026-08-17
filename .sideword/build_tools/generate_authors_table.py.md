---
style: plain
---

## <module> {doc}

This script generates an html table of contributors, with names and avatars.
The list is generated from scikit-learn's teams on GitHub, plus a small number
of hard-coded contributors.

The table should be updated for each new inclusion in the teams.
Generating the table requires admin rights.


## <module>#try/call:print {lead}
With authentication: up to 5000 requests per hour.

## <module>#try/except:IndexError/assign:auth {lead}
Without authentication: up to 60 requests per hour.

## group_iterable {doc}
Group iterable into lines

## get_contributors {doc}
Get the list of contributor profiles. Require admin rights.

## get_contributors#assign:members {lead}
get members of scikit-learn teams on GitHub

## get_contributors#for:team in [11523, 33471]/for:page in [1, 2] {trail}
30 per page

## get_contributors#assign:logins~1 {lead}
keep only the logins

## get_contributors#call:logins.extend~1 {lead}
add missing contributors with GitHub accounts

## get_contributors#call:logins.extend~2 {lead}
add missing contributors without GitHub accounts

## get_contributors#assign:logins~2 {lead}
remove duplicate

## get_contributors#call:logins.remove {lead}
remove CI

## get_contributors#assign:profiles~1 {lead}
get profiles from GitHub

## get_contributors#assign:profiles~2 {lead}
sort by last name

## get_profile {doc}
Get the GitHub profile from login

## get_profile#if:'name' not in profile/return {lead}
default profile if the login does not exist

## get_profile#if:'name' not in profile/else/assign:missing_names {lead}
fix missing names

## key {doc}
Get the last name in lower case
