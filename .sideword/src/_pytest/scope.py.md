---
style: plain
---

## <module> {doc}

Scope definition and related utilities.

Those are defined here, instead of in the 'fixtures' module because
their use is spread across many other pytest modules, and centralizing it in 'fixtures'
would cause circular references.

Also this makes the module light to import, as it should.


## Scope {doc}

    Represents one of the possible fixture scopes in pytest.

    Scopes are ordered from lower to higher, that is:

              ->>> higher ->>>

    Function < Class < Module < Package < Session

              <<<- lower  <<<-
    

## Scope.Function {lead}
Scopes need to be listed from lower to higher.

## Scope.next_lower {doc}
Return the next lower scope.

## Scope.next_higher {doc}
Return the next higher scope.

## Scope.from_user {doc}

        Given a scope name from the user, return the equivalent Scope enum. Should be used
        whenever we want to convert a user provided scope name to its enum object.

        If the scope name is invalid, construct a user friendly message and call pytest.fail.
        

## Scope.from_user#try/assign:scope {lead}
Holding this reference is necessary for mypy at the moment.

## HIGH_SCOPES {lead}
Ordered list of scopes which can contain many tests (in practice all except Function).
