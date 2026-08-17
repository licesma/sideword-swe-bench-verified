---
style: plain
---

## <module> {doc}

support for presenting detailed information in failing assertions.


## register_assert_rewrite {doc}
Register one or more module names to be rewritten on import.

    This function will make sure that this module or all modules inside
    the package will get their assert statements rewritten.
    Thus you should make sure to call this before the module is
    actually imported, usually in your __init__.py if you are a plugin
    using a package.

    :raise TypeError: if the given module names are not strings.
    

## DummyRewriteHook {doc}
A no-op import hook for when rewriting is disabled.

## AssertionState {doc}
State for the assertion plugin.

## install_importhook {doc}
Try to install the rewrite hook, raise SystemError if it fails.

## install_importhook#if:sys.platform.startswith("java") {lead}
Jython has an AST bug that make the assertion rewriting hook malfunction.

## pytest_collection#assign:assertstate {lead}
this hook is only called when test modules are collected
so for example not in the master process of pytest-xdist
(which does not collect test modules)

## pytest_runtest_setup {doc}
Setup the pytest_assertrepr_compare hook

    The newinterpret and rewrite modules will use util._reprcompare if
    it exists to use custom reporting via the
    pytest_assertrepr_compare hook.  This sets up this custom
    comparison for the test.
    

## pytest_runtest_setup.callbinrepr {doc}
Call the pytest_assertrepr_compare hook and prepare the result

        This uses the first result from the hook and then ensures the
        following:
        * Overly verbose explanations are truncated unless configured otherwise
          (eg. if running in verbose mode).
        * Embedded newlines are escaped to help util.format_explanation()
          later.
        * If the rewrite mode is used embedded %-characters are replaced
          to protect later % formatting.

        The result can be formatted by util.format_explanation() for
        pretty printing.
        

## pytest_assertrepr_compare {lead}
Expose this plugin's implementation for the pytest_assertrepr_compare hook
