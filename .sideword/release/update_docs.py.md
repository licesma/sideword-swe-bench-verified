---
style: plain
---

## main {doc}
Run this as ./update_docs.py SYMPY_DOC_GIT DOC_HTML_ZIP VERSION [--push]

    !!!!!!!!!!!!!!!!!
    NOTE: This is intended to be run as part of the release script.
    NOTE: This script will automatically push to the sympy_doc repo.
    !!!!!!!!!!!!!!!!!

    Args
    ====

    SYMPY_DOC_GIT: Path to the sympy_doc repo.
    DOC_HTML_ZIP: Path to the zip of the built html docs.
    VERSION: Version string of the release (e.g. "1.6")
    DEV_VERSION: Version string of the development version (e.g. "1.7.dev")
    --push (optional): Push the results (Warning this pushes direct to github)

    This script automates the "release docs" step described in the README of the
    sympy/sympy_doc repo:

    https://github.com/sympy/sympy_doc#release-docs
    

## update_docs#with:git_rollback_on_error(sympy_doc_git, branch='gh-pages') {lead}
We started with a clean tree so restore it on error

## update_docs#with:git_rollback_on_error(sympy_doc_git, branch='gh-pages')/call:run~1 {lead}
Delete docs for the last version

## update_docs#with:git_rollback_on_error(sympy_doc_git, branch='gh-pages')/call:extract_docs {lead}
Extract new docs in replacement

## update_docs#with:git_rollback_on_error(sympy_doc_git, branch='gh-pages')/call:run~2 {lead}
Commit new docs

## update_docs#with:git_rollback_on_error(sympy_doc_git, branch='gh-pages')/with:open(join(sympy_doc_git, 'versions.json'), 'w') {lead}
Update versions.json

## git_rollback_on_error.run {doc}
Run subprocess with cwd in sympy_doc

## git_rollback_on_error#try~1/call:run/arg:'git' {trail}
Error if tree is unclean
