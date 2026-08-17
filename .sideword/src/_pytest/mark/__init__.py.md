---
style: sphinx
---

## <module> {doc}
Generic mechanism for marking and selecting python functions.

## param {doc}
Specify a parameter in `pytest.mark.parametrize`_ calls or
    :ref:`parametrized fixtures <fixture-parametrize-marks>`.

    .. code-block:: python

        @pytest.mark.parametrize(
            "test_input,expected",
            [
                ("3+5", 8),
                pytest.param("6*9", 42, marks=pytest.mark.xfail),
            ],
        )
        def test_eval(test_input, expected):
            assert eval(test_input) == expected

    :param values: Variable args of the values of the parameter set, in order.
    :keyword marks: A single mark or a list of marks to be applied to this parameter set.
    :keyword str id: The id to attribute to this parameter set.
    

## KeywordMatcher {doc}
A matcher for keywords.

    Given a list of names, matches any substring of one of these names. The
    string inclusion check is case-insensitive.

    Will match on the name of colitem, including the names of its parents.
    Only matches names of items which are either a :class:`Class` or a
    :class:`Function`.

    Additionally, matches on names in the 'extra_keyword_matches' set of
    any item, as well as names directly assigned to test functions.
    

## KeywordMatcher.from_item#import:pytest {lead}
Add the names of the current item and any parent items.

## KeywordMatcher.from_item#call:mapped_names.update~1 {lead}
Add the names added as extra keywords to current or parent items.

## KeywordMatcher.from_item#assign:function_obj {lead}
Add the names attached to the current function through direct assignment.

## KeywordMatcher.from_item#call:mapped_names.update~2 {lead}
Add the markers to the keywords as we no longer handle them correctly.

## MarkMatcher {doc}
A matcher for markers which are present.

    Tries to match on any marker names, attached to the given colitem.
    
