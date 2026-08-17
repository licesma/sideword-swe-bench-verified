---
style: plain
---

## <module> {doc}
Transforms for HTML builder.

## KeyboardTransform {doc}
Transform :kbd: role to more detailed form.

    Before::

        <literal class="kbd">
            Control-x

    After::

        <literal class="kbd compound">
            <literal class="kbd">
                Control
            -
            <literal class="kbd">
                x
    

## KeyboardTransform.run#for:node in list(self.document.findall(matcher)) {lead}
this list must be pre-created as during iteration new nodes
are added which match the condition in the NodeMatcher.

## KeyboardTransform.run#for:node in list(self.document.findall(matcher))/while:parts/try/assign:sep {lead}
key separator (ex. -, +, ^)
