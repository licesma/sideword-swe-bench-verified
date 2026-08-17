---
style: plain
---

## <module> {doc}

Based on: http://wxpsvg.googlecode.com/svn/trunk/svg/pathdata.py
According to that project, this file is licensed under the LGPL


## Command {lead}
ParserElement.enablePackrat()

## Command {doc}
 Case insensitive but case preserving

## CaselessPreservingLiteral {doc}
 Like CaselessLiteral, but returns the match as found
        instead of as defined.
    

## CaselessPreservingLiteral.parseImpl#assign:exc {lead}
~ raise ParseException( instring, loc, self.errmsg )

## Sequence {doc}
 A sequence of the token

## floatingPointConstant {lead}
note that almost all these fields are optional, 
and this can match almost anything. We rely on Pythons built-in
float() function to clear out invalid values - loosely matching like this
speeds up parsing quite a lot

## nonnegativeNumber {lead}
same as FP constant but don't allow a - sign

## maybeComma {lead}
comma or whitespace can separate values all over the place in SVG

## lineTo {lead}
commands

## arcRadius {lead~1}
rx

## arcRadius {lead~2}
ry

## ellipticalArcArgument#arg:arcRadius + maybeComma + number + maybeComma + arcFlags + coordinatePair {lead~1}
rx, ry

## ellipticalArcArgument#arg:arcRadius + maybeComma + number + maybeComma + arcFlags + coordinatePair {lead~2}
rotation

## ellipticalArcArgument#arg:arcRadius + maybeComma + number + maybeComma + arcFlags + coordinatePair {lead~3}
large-arc-flag, sweep-flag

## ellipticalArcArgument#arg:arcRadius + maybeComma + number + maybeComma + arcFlags + coordinatePair {trail}
(x,y)

## horizontalLine {lead}
curve = Group(Command("C") + Arguments(coordinatePairTripleSequence))

## moveToDrawToCommands {lead}
~ number.debug = True
