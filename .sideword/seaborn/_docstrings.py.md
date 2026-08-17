---
style: plain
---

## DocstringComponents.__init__ {doc}
Read entries from a dict, optionally stripping outer whitespace.

## DocstringComponents.__getattr__ {doc}
Provide dot access to entries for clean raw docstrings.

## DocstringComponents.__getattr__#if:attr in self.entries/else/try/except:AttributeError/if:__debug__ {lead}
If Python is run with -OO, it will strip docstrings and our lookup
from self.entries will fail. We check for __debug__, which is actually
set to False by -O (it is True for normal execution).
But we only want to see an error when building the docs;
not something users should see, so this slight inconsistency is fine.

## DocstringComponents.from_nested_components {doc}
Add multiple sub-sets of components.

## DocstringComponents.from_function_params {doc}
Use the numpydoc parser to extract components from existing func.

## _core_params {lead~1}
TODO is "vector" the best term here? We mean to imply 1D data with a variety
of types?

## _core_params {lead~2}
TODO now that we can parse numpydoc style strings, do we need to define dicts
of docstring components, or just write out a docstring?

## _core_params#arg:data {trail}
TODO add link to user guide narrative when exists

## _seealso_blurbs#arg:scatterplot {lead}
Relational plots

## _seealso_blurbs#arg:displot {lead}
Distribution plots

## _seealso_blurbs#arg:stripplot {lead}
Categorical plots

## _seealso_blurbs#arg:jointplot {lead}
Multiples
