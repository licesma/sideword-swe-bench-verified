---
style: plain
---

## <module> {doc}

    utils.doclinter
    ~~~~~~~~~~~~~~~

    A linter for Sphinx docs

    :copyright: Copyright 2007-2019 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## lint#for:i, line in enumerate(document)/if:matched/elif:len(line) > MAX_LINE_LENGTH/if:re.match(r'^\s*\.\. ', line)/pass {lead}
ignore directives and hyperlink targets

## lint#for:i, line in enumerate(document)/if:matched/elif:len(line) > MAX_LINE_LENGTH/if:re.match(r'^\s*\.\. ', line)/elif:re.match(r'^\s*``[^`]+``$', line)/pass {lead}
ignore a very long literal string
