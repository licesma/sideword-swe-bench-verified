---
style: plain
---

## <module> {doc}
Simple tools to query github.com and gather stats about issues.

To generate a report for IPython 2.0, run:

    python github_stats.py --milestone 2.0 --since-tag rel-1.0.0


## <module> {lead}
-----------------------------------------------------------------------------
Imports
-----------------------------------------------------------------------------

## <module>#import:gh_api {post}
-----------------------------------------------------------------------------
Globals
-----------------------------------------------------------------------------

## round_hour {lead}
-----------------------------------------------------------------------------
Functions
-----------------------------------------------------------------------------

## _parse_datetime {doc}
Parse dates in the format returned by the Github API.

## issues2dict {doc}
Convert a list of issues to a dict, keyed by issue number.

## split_pulls {doc}
split a list of closed issues into non-PR Issues and Pull Requests

## issues_closed_since {doc}
Get all issues closed since a particular point in time. period
    can either be a datetime object, or a timedelta object. In the
    latter case, it is used as a time before the present.
    

## issues_closed_since#if:pulls/assign:filtered~2 {lead}
filter out PRs not against master (backports)

## sorted_by_field {doc}
Return a list of issues sorted by closing date date.

## report {doc}
Summary report about a list of issues, printing number and title.

## <module>#if:__name__ == "__main__" {lead}
-----------------------------------------------------------------------------
Main script
-----------------------------------------------------------------------------

## show_urls {lead}
Whether to add reST urls for all issues in printout.

## <module>#if:__name__ == "__main__"/if:opts.days {lead}
set `since` from days or git tag

## <module>#if:__name__ == "__main__"/assign:issues {lead}
For regular reports, it's nice to show them in reverse chronological order

## <module>#if:__name__ == "__main__"/call:print~2 {lead}
Print summary report we can directly include into release notes.

## since_tag {lead}
print git info, in addition to GitHub info:
