---
style: plain
---

## <module> {doc}
The index domain.

## IndexDomain {doc}
Mathematics domain.

## IndexDomain.process_doc {doc}
Process a document after it is read by the environment.

## IndexDirective {doc}

    Directive to add entries to the index.
    

## IndexRole.run#if:self.has_explicit_title/assign:title {lead}
if an explicit target is given, process it as a full entry

## IndexRole.run#if:self.has_explicit_title/else/if:self.target.startswith('!') {lead}
otherwise we just create a single entry
