---
style: plain
---

## <module> {doc}
The citation domain.

## CitationDomain {doc}
Domain for citations.

## CitationDomain.merge_domaindata#for:key, data in otherdata['citations'].items() {lead}
XXX duplicates?

## CitationDefinitionTransform {doc}
Mark citation definition labels as not smartquoted.

## CitationDefinitionTransform.apply#for:node in self.document.findall(nodes.citation)/assign:node['docname'] {lead}
register citation node to domain

## CitationDefinitionTransform.apply#for:node in self.document.findall(nodes.citation)/assign:label {lead}
mark citation labels as not smartquoted

## CitationReferenceTransform {doc}

    Replace citation references by pending_xref nodes before the default
    docutils transform tries to resolve them.
    

## CitationReferenceTransform.apply#for:node in self.document.findall(nodes.citation_reference)/call:domain.note_citation_reference {lead}
register reference node to domain
