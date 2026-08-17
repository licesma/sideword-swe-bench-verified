---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Contains a class to handle a validation result for a single VOTable
file.


## <module>#import:xml.parsers.expat {lead}
STDLIB

## <module>#import:astropy.io.votable~1 {lead}
VO

## Result.load_attributes {lead}
ATTRIBUTES

## Result.download_xml_content {lead}
VO XML

## Result.validate_vo#if:'xmllint' not in self/try {lead}
Now check the VO schema based on the version in
the file.

## Result.validate_vo#if:'xmllint' not in self/try/except:OSError {lead}
OSError is raised when XML file eats all memory and
system sends kill signal.
