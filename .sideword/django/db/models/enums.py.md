---
style: plain
---

## ChoicesMeta {doc}
A metaclass for creating a enum choices.

## ChoicesMeta.__new__#for:key in classdict._member_names/call:dict.__setitem__ {lead}
Use dict.__setitem__() to suppress defenses against double
assignment in enum's classdict.

## ChoicesMeta.__contains__#if:not isinstance(member, enum.Enum)/return {lead}
Allow non-enums to match against member values.

## Choices {doc}
Class for creating enumerated choices.

## Choices.__str__ {doc}

        Use value when cast to str, so that Choices set as model instance
        attributes are rendered as expected in templates and similar contexts.
        

## Choices.__repr__ {lead}
A similar format was proposed for Python 3.10.

## IntegerChoices {doc}
Class for creating enumerated integer choices.

## TextChoices {doc}
Class for creating enumerated string choices.
