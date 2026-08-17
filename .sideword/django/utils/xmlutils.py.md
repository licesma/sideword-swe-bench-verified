---
style: plain
---

## <module> {doc}

Utilities for XML generation/parsing.


## SimplerXMLGenerator.addQuickElement {doc}
Convenience method for adding an element with no children

## SimplerXMLGenerator.characters#if:content and re.search(r'[\x00-\x08\x0B-\x0C\x0E-\x1F]', content)/raise:UnserializableContentError {lead}
Fail loudly when content has control chars (unsupported in XML 1.0)
See https://www.w3.org/International/questions/qa-controls

## SimplerXMLGenerator.startElement#assign:sorted_attrs {lead}
Sort attrs for a deterministic output.
