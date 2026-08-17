---
style: plain
---

## get_commit_message {doc}
Retrieve the commit message.

## get_commit_message#if:os.environ["BUILD_REASON"] == "PullRequest"/assign:commit_id {lead}
By default pull requests use refs/pull/PULL_ID/merge as the source branch
which has a "Merge ID into ID" as a commit message. The latest commit
message is the second to last commit

## get_commit_message#assign:commit_message {lead}
Sanitize the commit message to avoid introducing a vulnerability: a PR
submitter could include the "##vso" special marker in their commit
message to attempt to obfuscate the injection of arbitrary commands in
the Azure pipeline.

This can be a problem if the PR reviewers do not pay close enough
attention to the full commit message prior to clicking the merge button
and as a result make the inject code run in a protected branch with
elevated access to CI secrets. On a protected branch, Azure
already sanitizes `BUILD_SOURCEVERSIONMESSAGE`, but the message
will still be sanitized here out of precaution.

## <module>#if:__name__ == "__main__"/if:args.only_show_message/else/call:print~1 {lead}
set the environment variable to be propagated to other steps

## <module>#if:__name__ == "__main__"/if:args.only_show_message/else/call:print~2/arg:f"commit message: {commit_message}" {trail}
helps debugging
