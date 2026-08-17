---
style: plain
---

## pytest_fixture_setup#if:request.config.option.setupshow/if:hasattr(request, "param")/if:fixturedef.ids {lead}
Save the fixture parameter so ._show_fixture_action() can
display it now and during the teardown (in .finish()).

## _show_fixture_action#assign:scope_indent {lead}
Use smaller indentation the higher the scope: Session = 0, Package = 1, etc.

## _show_fixture_action#call:tw.write~2/arg:"{step} {scope} {fixture}".format( step=msg.ljust(8), scope=fixturedef.scope[0].upper(), fixture=fixturedef.argname, )/arg:step/arg:8 {trail}
align the output to TEARDOWN
