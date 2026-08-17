---
style: plain
---

## <module> {doc}

A tool generate AUTHORS. We started tracking authors before moving to git, so
we have to do some manual rearrangement of the git history authors in order to
get the order in AUTHORS.


## <module>#assign:git_people~2 {lead}
Remove duplicates, keeping the original order

## <module>#call:move~1 {lead}
Do the few changes necessary in order to reproduce AUTHORS:

## <module>#call:move~1/arg:git_people {trail}
Ondřej Čertík

## <module>#call:move~2/arg:git_people {trail}
Fabian Pedregosa

## <module>#call:move~3/arg:git_people {trail}
Jurjen N.E. Bos

## <module>#call:move~4/arg:git_people {trail}
Brian Jorgensen

## <module>#call:git_people.pop~1/arg:12 {trail}
Kirill Smelkov

## <module>#call:move~5/arg:git_people {trail}
Sebastian Krämer

## <module>#call:move~6/arg:git_people {trail}
Case Van Horsen

## <module>#call:move~7/arg:git_people {trail}
Aaron Meurer

## <module>#call:move~8/arg:git_people {trail}
Andrew Docherty

## <module>#call:move~9/arg:git_people {trail}
Chris Smith

## <module>#call:move~10/arg:git_people {trail}
Kevin Goodsell

## <module>#call:move~11/arg:git_people {trail}
James Pearson

## <module>#call:git_people.pop~2/arg:226 {trail}
Sergey B Kirpichev
