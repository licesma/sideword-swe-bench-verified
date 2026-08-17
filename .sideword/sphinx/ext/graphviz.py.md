---
style: plain
---

## <module> {doc}

    sphinx.ext.graphviz
    ~~~~~~~~~~~~~~~~~~~

    Allow graphviz-formatted graphs to be included in Sphinx-generated
    documents inline.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ClickableMapDefinition {doc}
A manipulator for clickable map file of graphviz.

## ClickableMapDefinition.parse#if:self.id == '%3'/assign:hashed {lead}
graphviz generates wrong ID if graph name not specified
https://gitlab.com/graphviz/graphviz/issues/1327

## ClickableMapDefinition.generate_clickable_map {doc}
Generate clickable map tags if clickable item exists.

        If not exists, this only returns empty string.
        

## Graphviz {doc}

    Directive to insert arbitrary dot markup.
    

## Graphviz.option_spec#key:graphviz_dot {trail}
an old alias of `layout` option

## GraphvizSimple {doc}

    Directive to insert arbitrary dot markup.
    

## GraphvizSimple.option_spec#key:graphviz_dot {trail}
an old alias of `layout` option

## render_dot {doc}
Render graphviz code into a PNG or PDF output file.

## render_dot_html#if:fname is None/else/if:format == 'svg'/else/with:open(outfn + '.map', encoding='utf-8')/if:imgmap.clickable/call:self.body.append~1 {lead}
has a map

## render_dot_html#if:fname is None/else/if:format == 'svg'/else/with:open(outfn + '.map', encoding='utf-8')/if:imgmap.clickable/else/call:self.body.append~1 {lead}
nothing in image map
