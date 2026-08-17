
module_level_variable1 = 12345

module_level_variable2 = 98765
"""int: Module level variable documented inline.

The docstring may span multiple lines. The type may optionally be specified
on the first line, separated by a colon.
"""


def function_with_types_in_docstring(param1, param2):
    pass


def function_with_pep484_type_annotations(param1: int, param2: str) -> bool:
    pass


def module_level_function(param1, param2=None, *args, **kwargs):
    if param1 == param2:
        raise ValueError('param1 may not be equal to param2')
    return True


def example_generator(n):
    """Generators have a ``Yields`` section instead of a ``Returns`` section.

    Args:
        n (int): The upper limit of the range to generate, from 0 to `n` - 1.

    Yields:
        int: The next number in the range of 0 to `n` - 1.

    Examples:
        Examples should be written in doctest format, and should illustrate how
        to use the function.

        >>> print([i for i in example_generator(4)])
        [0, 1, 2, 3]

    """
    yield from range(n)


class ExampleError(Exception):

    def __init__(self, msg, code):
        self.msg = msg
        self.code = code


class ExampleClass:

    def __init__(self, param1, param2, param3):
        self.attr1 = param1
        self.attr2 = param2
        self.attr3 = param3

        self.attr4 = ['attr4']

        self.attr5 = None
        """str: Docstring *after* attribute, with type specified."""

    @property
    def readonly_property(self):
        return 'readonly_property'

    @property
    def readwrite_property(self):
        return ['readwrite_property']

    @readwrite_property.setter
    def readwrite_property(self, value):
        value

    def example_method(self, param1, param2):
        return True

    def __special__(self):
        pass

    def __special_without_docstring__(self):
        pass

    def _private(self):
        pass

    def _private_without_docstring(self):
        pass

class ExamplePEP526Class:

    attr1: str
    attr2: int
