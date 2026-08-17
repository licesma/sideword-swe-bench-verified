---
style: plain
---

## <module> {doc}

    sphinx.builders.html.transforms
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Transforms for HTML builder.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## KeyboardTransform {doc}
Transform :kbd: role to more detailed form.

    Before::

        <literal class="kbd">
            Control-x

    After::

        <literal class="kbd">
            <literal class="kbd">
                Control
            -
            <literal class="kbd">
                x
    

## KeyboardTransform.run#for:node in self.document.traverse(matcher)/while:parts/try/assign:sep {lead}
key separator (ex. -, +, ^)
