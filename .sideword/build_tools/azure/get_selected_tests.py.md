---
style: plain
---

## get_selected_tests {doc}
Parse the commit message to check if pytest should run only specific tests.

    If so, selected tests will be run with SKLEARN_TESTS_GLOBAL_RANDOM_SEED="all".

    The commit message must take the form:
        <title> [all random seeds]
        <test_name_1>
        <test_name_2>
        ...
    

## selected_tests {lead}
set the environment variable to be propagated to other steps

## <module>#if:__name__ == "__main__"/if:selected_tests/call:print~2/arg:f"selected tests: {selected_tests}" {trail}
helps debugging
