---
style: plain
---

## <module> {doc}

    sphinx.ext.viewcode
    ~~~~~~~~~~~~~~~~~~~

    Add links to module code in Python object descriptions.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## _get_full_modname#try/except:AttributeError/call:logger.verbose {lead}
sphinx.ext.viewcode can't follow class instance attribute
then AttributeError logging output only verbose mode.

## _get_full_modname#try/except:Exception/call:logger.verbose~1 {lead}
sphinx.ext.viewcode follow python domain directives.
because of that, if there are no real modules exists that specified
by py:function or other directives, viewcode emits a lot of warnings.
It should be displayed only verbose mode.

## doctree_read#for:objnode in doctree.traverse(addnodes.desc)/for:signode in objnode/if:fullname in names/continue {lead}
only one link per name, please

## env_merge_info#if:not hasattr(env, '_viewcode_modules') {lead}
create a _viewcode_modules dict on the main environment

## env_merge_info#call:env._viewcode_modules.update {lead}
now merge in the information from the subprocess

## missing_reference#if:node['reftype'] == 'viewcode' {lead}
resolve our "viewcode" reference nodes -- they need special treatment

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:pagename {lead}
construct a page name for the highlighted source

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/if:env.config.highlight_language in ('python3', 'default', 'none') {lead}
highlight the source using the builder's highlighter

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:lines {lead}
split the code into lines

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:before, after {lead}
split off wrap markup from the first line of the actual code

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:maxindex {lead}
nothing to do for the last line; it always starts with </pre> anyway
now that we have code lines (starting at index 1), insert anchors for
the collected tags (HACK: this only works if the tag boundaries are
properly nested!)

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:parents {lead}
try to find parents (for submodules)

## collect_pages#for:modname, entry in status_iterator( sorted(env._viewcode_modules.items()), __('highlighting module code... '), "blue", len(env._viewcode_modules), app.verbosity, lambda x: x[0])/assign:context {lead}
putting it all together

## collect_pages#assign:stack {lead}
the stack logic is needed for using nested lists for submodules

## setup#call:app.add_event~1 {lead}
app.add_config_value('viewcode_include_modules', [], 'env')
app.add_config_value('viewcode_exclude_modules', [], 'env')
