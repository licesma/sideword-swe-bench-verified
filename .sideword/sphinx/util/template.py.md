---
style: plain
---

## <module> {doc}

    sphinx.util.template
    ~~~~~~~~~~~~~~~~~~~~

    Templates utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## FileRenderer.__init__#if:isinstance(search_path, str)/else/assign:search_path {lead}
filter "None" paths

## LaTeXRenderer.__init__#assign:escape {lead}
use texescape as escape filter

## LaTeXRenderer.__init__#assign:self.env.variable_start_string {lead}
use JSP/eRuby like tagging instead because curly bracket; the default
tagging of jinja2 is not good for LaTeX sources.

## ReSTRenderer.__init__#call:self.env.extend {lead}
add language to environment

## ReSTRenderer.__init__#assign:self.env.filters['e'] {lead}
use texescape as escape filter

## SphinxTemplateLoader {doc}
A loader supporting template inheritance

## SphinxTemplateLoader.get_source#if:template.startswith('!')/assign:loaders {lead}
search a template from ``system_templates_paths``
