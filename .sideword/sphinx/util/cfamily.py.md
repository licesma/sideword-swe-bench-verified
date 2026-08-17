---
style: plain
---

## <module> {doc}

    sphinx.util.cfamily
    ~~~~~~~~~~~~~~~~~~~

    Utility functions common to the C and C++ domains.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## char_literal_re {lead}
the ending word boundary is important for distinguishing between suffixes and UDLs in C++

## NoOldIdError.description#decorator:property {lead}
Used to avoid implementing unneeded id generation for old id schemes.

## ASTAttribute {lead}
\###############################################################################
Attributes
\###############################################################################

## ASTIdAttribute {doc}
For simple attributes defined by the user.

## ASTParenAttribute {doc}
For paren attributes defined by the user.

## ASTBaseParenExprList {lead}
\###############################################################################

## UnsupportedMultiCharacterCharLiteral {lead}
\###############################################################################

## BaseParser.location {trail}
for warnings

## BaseParser.allowFallbackExpressionParsing {lead}
in our tests the following is set to False to capture bad parsing

## BaseParser.status#assign:indicator {lead}
for debugging

## BaseParser.id_attributes#decorator:property {lead}
\###############################################################################

## BaseParser._parse_balanced_token_seq#assign:brackets {lead}
TODO: add handling of string literals and similar

## BaseParser._parse_attribute#assign:startPos {lead}
try C++11 style

## BaseParser._parse_attribute#if:self.skip_string_and_ws('[')/if:not self.skip_string('[')/else/assign:arg {lead}
TODO: actually implement the correct grammar

## BaseParser._parse_attribute#if:self.skip_word_and_ws('__attribute__') {lead}
try GNU style

## BaseParser._parse_attribute#for:id in self.id_attributes {lead}
try the simple id attributes defined by the user

## BaseParser._parse_attribute#for:id in self.paren_attributes {lead}
try the paren attributes defined by the user
