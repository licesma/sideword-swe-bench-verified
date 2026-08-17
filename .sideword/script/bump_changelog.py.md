---
style: plain
---

## <module> {lead~1}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {lead~2}
ORIGINAL here: https://github.com/PyCQA/astroid/blob/main/script/bump_changelog.py
DO NOT MODIFY DIRECTLY

## get_next_versions#if:version_type == VersionType.PATCH/return {lead}
"2.6.1" => ["2.6.2"]

## get_next_versions#if:version_type == VersionType.MINOR/assert:version.endswith(".0") {lead}
"2.6.0" => ["2.7.0", "2.6.1"]

## get_next_versions#if:version_type == VersionType.MINOR/else/assert:version.endswith(".0.0") {lead}
"3.0.0" => ["3.1.0", "3.0.1"]

## do_checks#if:version_type in [VersionType.MAJOR, VersionType.MINOR] {lead}
There is only one field where the release date is TBA

## do_checks#assert:content.count(wn_this_version) == 1 {lead}
There is already a release note for the version we want to release

## do_checks#assert:content.count(wn_next_version) == 0 {lead}
There is no release notes for the next version
