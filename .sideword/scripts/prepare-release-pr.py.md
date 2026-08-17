---
style: plain
---

## <module> {doc}

This script is part of the pytest release process which is triggered manually in the Actions
tab of the repository.

The user will need to enter the base branch to start the release from (for example
``6.1.x`` or ``main``) and if it should be a major release.

The appropriate version will be obtained based on the given branch automatically.

After that, it will create a release using the `release` tox environment, and push a new PR.

**Token**: currently the token from the GitHub Actions is used, pushed with
`pytest bot <pytestbot@gmail.com>` commit author.


## prepare_release_pr#assign:cmdline {lead}
important to use tox here because we have changed branches, so dependencies
might have changed as well

## prepare_release_pr#assign:cmdline/item:release_branch {trail}
doc_version
