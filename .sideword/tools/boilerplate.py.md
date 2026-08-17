---
style: numpy
---

## <module> {doc}

Script to autogenerate pyplot wrappers.

When this script is run, the current contents of pyplot are
split into generatable and non-generatable content (via the magic header
:attr:`PYPLOT_MAGIC_HEADER`) and the generatable content is overwritten.
Hence, the non-generatable content should be edited in the pyplot.py file
itself, whereas the generatable content must be edited via templates in
this file.


## <module>#import:enum {lead}
Although it is possible to dynamically generate the pyplot functions at
runtime with the proper signatures, a static pyplot.py is simpler for static
analysis tools to parse.

## <module>#import:numpy {lead}
This line imports the installed copy of matplotlib, and not the local copy.

## enum_str_back_compat_patch {lead}
we need to define a custom str because py310 change
In Python 3.10 the repr and str representation of Enums changed from

 str: 'ClassName.NAME' -> 'NAME'
 repr: '<ClassName.NAME: value>' -> 'ClassName.NAME'

which is more consistent with what str/repr should do, however this breaks
boilerplate which needs to get the ClassName.NAME version in all versions of
Python. Thus, we locally monkey patch our preferred str representation in
here.

bpo-40066
https://github.com/python/cpython/pull/22392/

## <module>#if:str(MouseButton.LEFT) != 'MouseButton.Left' {lead}
only monkey patch if we have to.

## PYPLOT_MAGIC_HEADER {lead}
This is the magic line that must exist in pyplot, after which the boilerplate
content will be appended.

## CMAP_TEMPLATE {trail}
Colormap functions.

## value_formatter {doc}

    Format function default values as needed for inspect.formatargspec.
    The interesting part is a hard-coded list of functions used
    as defaults in pyplot methods.
    

## value_formatter.__init__#if:value is mlab.detrend_none/elif:isinstance(value, Enum)/assign:self._repr {lead}
Enum str is Class.Name whereas their repr is <Class.Name: value>.

## generate_function {doc}

    Create a wrapper function *pyplot_name* calling *call_name*.

    Parameters
    ----------
    name : str
        The function to be created.
    called_fullname : str
        The method to be wrapped in the format ``"Class.method"``.
    template : str
        The template to be used. The template must contain {}-style format
        placeholders. The following placeholders are filled in:

        - name: The function name.
        - signature: The function signature (including parentheses).
        - called_name: The name of the called function.
        - call: Parameters passed to *called_name* (including parentheses).

    **kwargs
        Additional parameters are passed to ``template.format()``.
    

## generate_function#assign:class_name, called_name {lead}
Get signature of wrapped function.

## generate_function#if:decorator and decorator.func is _api.make_keyword_only {lead}
Generate the wrapper with the non-kwonly signature, as it will get
redecorated with make_keyword_only by _copy_docstring_and_deprecators.

## generate_function#assign:params {lead}
Replace self argument.

## generate_function#if:len('def ' + name + signature) >= 80/assign:signature {lead}
Move opening parenthesis before newline.

## generate_function#assign:call {lead~1}
How to call the wrapped function.

## generate_function#assign:call {lead~2}
Pass "intended-as-positional" parameters positionally to avoid
forcing third-party subclasses to reproduce the parameter names.

## generate_function#assign:call {lead~3}
Only pass the data kwarg if it is actually set, to avoid forcing
third-party subclasses to support it.

## generate_function#assign:call {lead~4}
Avoid linebreaks in the middle of the expression, by using \0 as a
placeholder that will be substituted after wrapping.

## generate_function#assign:call {lead~5}
Intentionally crash for Parameter.POSITIONAL_ONLY.

## generate_function#assign:MAX_CALL_PREFIX {trail}
len('    __ret = gca().')

## generate_function#for:reserved in ('gca', 'gci', 'gcf', '__ret') {lead}
Bail out in case of name collision.

## boilerplate_gen {doc}
Generator of lines for the automated part of pyplot.

## boilerplate_gen#assign:_axes_commands {lead}
These methods are all simple wrappers of Axes methods by the same name.

## boilerplate_gen#assign:_axes_commands/item:'sci:_sci' {lead}
pyplot name : real name

## boilerplate_gen#for:name in cmaps {lead}
add all the colormaps (autumn, hsv, ....)

## <module>#if:__name__ == '__main__'/if:len(sys.argv) > 1 {lead}
Write the matplotlib.pyplot file.
