---
style: plain
---

## <module> {doc}

Script used to publish GitHub release notes extracted from CHANGELOG.rst.

This script is meant to be executed after a successful deployment in GitHub actions.

Uses the following environment variables:

* GIT_TAG: the name of the tag of the current commit.
* GH_RELEASE_NOTES_TOKEN: a personal access token with 'repo' permissions.

  Create one at:

    https://github.com/settings/tokens

  This token should be set in a secret in the repository, which is exposed as an
  environment variable in the main.yml workflow file.

The script also requires ``pandoc`` to be previously installed in the system.

Requires Python3.6+.


## parse_changelog#for:line in changelog_lines/if:m/if:m.group(1) == tag_name {lead}
found the version we want: start to consume lines until we find the next version title

## parse_changelog#for:line in changelog_lines/if:m/if:m.group(1) == tag_name/elif:consuming_version {lead}
found a new version title while parsing the version we want: break out
