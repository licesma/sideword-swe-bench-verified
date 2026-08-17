---
style: plain
---

## <module> {doc}
Creates or updates an issue if the CI fails. This is useful to keep track of
scheduled jobs that are failing repeatedly.

This script depends on:
- `defusedxml` for safer parsing for xml
- `PyGithub` for interacting with GitHub

The GitHub token only requires the `repo:public_repo` scope are described in
https://docs.github.com/en/developers/apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes.
This scope allows the bot to create and edit its own issues. It is best to use a
github account that does **not** have commit access to the public repo.


## get_issue#return {lead}
Return issue if it exist

## create_or_update_issue#assign:link {lead}
Interact with GitHub API to create issue

## create_or_update_issue#if:original_body_length > max_body_length {lead}
Avoid "body is too long (maximum is 65536 characters)" error from github REST API

## create_or_update_issue#if:issue is None/assign:header {lead}
Create new issue

## create_or_update_issue#if:issue is None/else/assign:header {lead}
Update existing issue

## close_issue_if_opened#if:issue is not None/for:comment in issue.get_comments() {lead}
New comment if "## CI is no longer failing!" comment does not exist
If it does exist update the original comment which includes the new date

## close_issue_if_opened#if:issue is not None/for:comment in issue.get_comments()/else {trail}
no break

## tree {lead}
Find failures in junit file

## error {lead}
Check if test collection failed

## <module>#if:error is not None/call:failure_cases.append {lead}
Get information for test collection error

## body_list {lead}
Create content for issue
