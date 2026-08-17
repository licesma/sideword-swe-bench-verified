---
style: plain
---

## <module> {doc}
A Sphinx extension for linking to your project's issue tracker.

Copyright 2014 Steven Loria

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.


## user_role {doc}
Sphinx role for linking to a user profile. Defaults to linking to
    Github profiles, but the profile URIS can be configured via the
    ``issues_user_uri`` config value.
    Examples: ::
        :user:`sloria`
    Anchor text also works: ::
        :user:`Steven Loria <sloria>`
    

## cve_role {doc}
Sphinx role for linking to a CVE on https://cve.mitre.org.
    Examples: ::
        :cve:`CVE-2018-17175`
    

## IssueRole.make_node#if:repo_match {trail}
External repo

## setup#call:app.add_config_value~1 {lead}
Format template for issues URI
e.g. 'https://github.com/sloria/marshmallow/issues/{issue}

## setup#call:app.add_config_value~2 {lead}
Format template for PR URI
e.g. 'https://github.com/sloria/marshmallow/pull/{issue}

## setup#call:app.add_config_value~3 {lead}
Format template for commit URI
e.g. 'https://github.com/sloria/marshmallow/commits/{commit}

## setup#call:app.add_config_value~4 {lead}
Shortcut for Github, e.g. 'sloria/marshmallow'

## setup#call:app.add_config_value~5 {lead}
Format template for user profile URI
e.g. 'https://github.com/{user}'
