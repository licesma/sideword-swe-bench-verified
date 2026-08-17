---
style: plain
---

## <module> {doc}

Sphinx plugins for Django documentation.


## simple_option_desc_re {lead}
RE for option descriptions without a '--' prefix

## VersionDirective.run#try/except:ExtensionError/call:env.note_versionchange {lead}
Sphinx < 1.8: Domain 'changeset' is not registered

## DjangoHTMLTranslator {doc}

    Django-specific reST to HTML tweaks.
    

## DjangoHTMLTranslator.visit_table {lead}
Don't use border=1, which docutils does by default.

## DjangoHTMLTranslator._table_row_index {trail}
Needed by Sphinx

## DjangoHTMLTranslator.visit_desc_parameterlist#call:self.body.append/arg:'(' {trail}
by default sphinx puts <big> around the "("

## DjangoHTMLTranslator.version_text {lead}

Turn the "new in version" stuff (versionadded/versionchanged) into a
better callout -- the Sphinx default is just a little span,
which is a bit less obvious that I'd like.

FIXME: these messages are all hardcoded in English. We need to change
that to accommodate other language docs, but I can't work out how to make
that work.


## DjangoHTMLTranslator.visit_section {lead}
Give each section a unique ID -- nice for custom CSS hooks

## DjangoStandaloneHTMLBuilder {doc}

    Subclass to add some extra things we need.
    

## ConsoleNode {doc}

    Custom node to override the visit/depart event handlers at registration
    time. Wrap a literal_block object and defer to it.
    

## visit_console_dummy {doc}
Defer to the corresponding parent's handler.

## depart_console_dummy {doc}
Defer to the corresponding parent's handler.

## visit_console_html {doc}
Generate HTML for the console directive.

## visit_console_html#if:self.builder.name in ('djangohtml', 'json') and node['win_console_text']/assign:self.document._console_directive_used_flag {lead}
Put a mark on the document object signaling the fact the directive
has been used on it.

## ConsoleDirective {doc}

    A reStructuredText directive which renders a two-tab code block in which
    the second tab shows a Windows command line equivalent of the usual
    Unix-oriented examples.
    

## ConsoleDirective.WIN_PROMPT {lead}
The 'doscon' Pygments formatter needs a prompt like this. '>' alone
won't do it because then it simply paints the whole command line as a
grey comment with no highlighting at all.

## ConsoleDirective.run#if:env.app.builder.name not in ('djangohtml', 'json') {lead}
Only do work when the djangohtml HTML Sphinx builder is being used,
invoke the default behavior for the rest.

## ConsoleDirective.run#assign:win_content {lead}
Only add the tabbed UI if there is actually a Windows-specific
version of the CLI example.

## ConsoleDirective.run#return {lead}
Replace the literal_node object returned by Sphinx's CodeBlock with
the ConsoleNode wrapper.

## html_page_context_hook#assign:context['include_console_assets'] {lead}
Put a bool on the context used to render the template. It's used to
control inclusion of console-tabs.css and activation of the JavaScript.
This way it's include only from HTML files rendered from reST files where
the ConsoleDirective is used.
