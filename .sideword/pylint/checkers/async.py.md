---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checker for anything related to the async protocol (PEP 492).

## AsyncChecker.visit_asyncwith#for:ctx_mgr, _ in node.items/if:isinstance(inferred, nodes.AsyncFunctionDef)/if:decorated_with(inferred, self._async_generators) {lead}
Check if we are dealing with a function decorated
with contextlib.asynccontextmanager.

## AsyncChecker.visit_asyncwith#for:ctx_mgr, _ in node.items/if:isinstance(inferred, nodes.AsyncFunctionDef)/elif:isinstance(inferred, astroid.bases.AsyncGenerator)/if:decorated_with(inferred.parent, self._async_generators) {lead}
Check if we are dealing with a function decorated
with contextlib.asynccontextmanager.

## AsyncChecker.visit_asyncwith#for:ctx_mgr, _ in node.items/if:isinstance(inferred, nodes.AsyncFunctionDef)/else/try/except:astroid.exceptions.NotFoundError/if:isinstance(inferred, astroid.Instance)/if:not checker_utils.has_known_bases(inferred) {lead}
If we do not know the bases of this class,
just skip it.

## AsyncChecker.visit_asyncwith#for:ctx_mgr, _ in node.items/if:isinstance(inferred, nodes.AsyncFunctionDef)/else/try/except:astroid.exceptions.NotFoundError/if:isinstance(inferred, astroid.Instance)/if:"not-async-context-manager" in self.linter.config.ignored_checks_for_mixins and self._mixin_class_rgx.match(inferred.name) {lead}
Ignore mixin classes if they match the rgx option.
