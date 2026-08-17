---
style: plain
---

## <module> {doc}

This script generates an html table of contributors, with names and avatars.
The list is generated from scikit-learn's teams on GitHub, plus a small number
of hard-coded contributors.

The table should be updated for each new inclusion in the teams.
Generating the table requires admin rights.


## get_contributors {doc}
Get the list of contributor profiles. Require admin rights.

## get_contributors#assign:core_devs~1 {lead}
get core devs and contributor experience team

## get_contributors#for:team_slug, lst in zip( (core_devs_slug, contributor_experience_team_slug, comm_team_slug), (core_devs, contributor_experience_team, comm_team), )/for:page in [1, 2] {trail}
30 per page

## get_contributors#assign:members~1 {lead}
get members of scikit-learn on GitHub

## get_contributors#for:page in [1, 2, 3] {trail}
30 per page

## get_contributors#assign:core_devs~2 {lead}
keep only the logins

## get_contributors#assign:members~3 {lead}
add missing contributors with GitHub accounts

## get_contributors#assign:members~4 {lead}
add missing contributors without GitHub accounts

## get_contributors#assign:members~5 {lead}
remove CI bots

## get_contributors#assign:contributor_experience_team~3 {lead}
remove ogrisel from contributor_experience_team

## get_contributors#assign:emeritus_comm_team~1 {lead}
hard coded

## get_contributors#assign:comm_team~3/item:"reshamas" {trail}
in the comm team but not on the web page

## get_contributors#assign:core_devs~3 {lead}
get profiles from GitHub

## get_contributors#assign:core_devs~4 {lead}
sort by last name

## get_profile {doc}
Get the GitHub profile from login

## get_profile#assign:missing_names {lead}
fix missing names

## key {doc}
Get a sorting key based on the lower case last name, then firstname
