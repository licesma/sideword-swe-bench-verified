
import io
import re
from textwrap import dedent
from warnings import warn

from astropy import config as _config
from astropy.utils.exceptions import AstropyWarning

__all__ = [
    "Conf",
    "conf",
    "warn_or_raise",
    "vo_raise",
    "vo_reraise",
    "vo_warn",
    "warn_unknown_attrs",
    "parse_vowarning",
    "VOWarning",
    "VOTableChangeWarning",
    "VOTableSpecWarning",
    "UnimplementedWarning",
    "IOWarning",
    "VOTableSpecError",
]


class Conf(_config.ConfigNamespace):

    max_warnings = _config.ConfigItem(
        10,
        "Number of times the same type of warning is displayed before being suppressed",
        cfgtype="integer",
    )


conf = Conf()


def _format_message(message, name, config=None, pos=None):
    if config is None:
        config = {}
    if pos is None:
        pos = ("?", "?")
    filename = config.get("filename", "?")
    return f"{filename}:{pos[0]}:{pos[1]}: {name}: {message}"


def _suppressed_warning(warning, config, stacklevel=2):
    warning_class = type(warning)
    config.setdefault("_warning_counts", dict()).setdefault(warning_class, 0)
    config["_warning_counts"][warning_class] += 1
    message_count = config["_warning_counts"][warning_class]
    if message_count <= conf.max_warnings:
        if message_count == conf.max_warnings:
            warning.formatted_message += (
                " (suppressing further warnings of this type...)"
            )
        warn(warning, stacklevel=stacklevel + 1)


def warn_or_raise(
    warning_class, exception_class=None, args=(), config=None, pos=None, stacklevel=1
):
    if config is None:
        config = {}
    config_value = config.get("verify", "warn")
    if config_value == "exception":
        if exception_class is None:
            exception_class = warning_class
        vo_raise(exception_class, args, config, pos)
    elif config_value == "warn":
        vo_warn(warning_class, args, config, pos, stacklevel=stacklevel + 1)


def vo_raise(exception_class, args=(), config=None, pos=None):
    if config is None:
        config = {}
    raise exception_class(args, config, pos)


def vo_reraise(exc, config=None, pos=None, additional=""):
    if config is None:
        config = {}
    message = _format_message(str(exc), exc.__class__.__name__, config, pos)
    if message.split()[0] == str(exc).split()[0]:
        message = str(exc)
    if len(additional):
        message += " " + additional
    exc.args = (message,)
    raise exc


def vo_warn(warning_class, args=(), config=None, pos=None, stacklevel=1):
    if config is None:
        config = {}
    if config.get("verify", "warn") != "ignore":
        warning = warning_class(args, config, pos)
        _suppressed_warning(warning, config, stacklevel=stacklevel + 1)


def warn_unknown_attrs(element, attrs, config, pos, good_attr=[], stacklevel=1):
    for attr in attrs:
        if attr not in good_attr:
            vo_warn(W48, (attr, element), config, pos, stacklevel=stacklevel + 1)


_warning_pat = re.compile(
    r":?(?P<nline>[0-9?]+):(?P<nchar>[0-9?]+): "
    + r"((?P<warning>[WE]\d+): )?(?P<rest>.*)$"
)


def parse_vowarning(line):
    result = {}
    match = _warning_pat.search(line)
    if match:
        result["warning"] = warning = match.group("warning")
        if warning is not None:
            result["is_warning"] = warning[0].upper() == "W"
            result["is_exception"] = not result["is_warning"]
            result["number"] = int(match.group("warning")[1:])
            result["doc_url"] = f"io/votable/api_exceptions.html#{warning.lower()}"
        else:
            result["is_warning"] = False
            result["is_exception"] = False
            result["is_other"] = True
            result["number"] = None
            result["doc_url"] = None
        try:
            result["nline"] = int(match.group("nline"))
        except ValueError:
            result["nline"] = 0
        try:
            result["nchar"] = int(match.group("nchar"))
        except ValueError:
            result["nchar"] = 0
        result["message"] = match.group("rest")
        result["is_something"] = True
    else:
        result["warning"] = None
        result["is_warning"] = False
        result["is_exception"] = False
        result["is_other"] = False
        result["is_something"] = False
        if not isinstance(line, str):
            line = line.decode("utf-8")
        result["message"] = line

    return result


class VOWarning(AstropyWarning):

    default_args = ()
    message_template = ""

    def __init__(self, args, config=None, pos=None):
        if config is None:
            config = {}
        if not isinstance(args, tuple):
            args = (args,)
        msg = self.message_template.format(*args)

        self.formatted_message = _format_message(
            msg, self.__class__.__name__, config, pos
        )
        Warning.__init__(self, self.formatted_message)

    def __str__(self):
        return self.formatted_message

    @classmethod
    def get_short_name(cls):
        if len(cls.default_args):
            return cls.message_template.format(*cls.default_args)
        return cls.message_template


class VOTableChangeWarning(VOWarning, SyntaxWarning):
    pass


class VOTableSpecWarning(VOWarning, SyntaxWarning):
    pass


class UnimplementedWarning(VOWarning, SyntaxWarning):
    pass


class IOWarning(VOWarning, RuntimeWarning):
    pass


class VOTableSpecError(VOWarning, ValueError):
    pass


class W01(VOTableSpecWarning):

    message_template = "Array uses commas rather than whitespace"


class W02(VOTableSpecWarning):

    message_template = "{} attribute '{}' is invalid.  Must be a standard XML id"
    default_args = ("x", "y")


class W03(VOTableChangeWarning):

    message_template = "Implicitly generating an ID from a name '{}' -> '{}'"
    default_args = ("x", "y")


class W04(VOTableSpecWarning):

    message_template = "content-type '{}' must be a valid MIME content type"
    default_args = ("x",)


class W05(VOTableSpecWarning):

    message_template = "'{}' is not a valid URI"
    default_args = ("x",)


class W06(VOTableSpecWarning):

    message_template = "Invalid UCD '{}': {}"
    default_args = ("x", "explanation")


class W07(VOTableSpecWarning):

    message_template = "Invalid astroYear in {}: '{}'"
    default_args = ("x", "y")


class W08(VOTableSpecWarning):

    message_template = "'{}' must be a str or bytes object"

    default_args = ("x",)


class W09(VOTableSpecWarning):

    message_template = "ID attribute not capitalized"


class W10(VOTableSpecWarning):

    message_template = "Unknown tag '{}'.  Ignoring"
    default_args = ("x",)


class W11(VOTableSpecWarning):

    message_template = "The gref attribute on LINK is deprecated in VOTable 1.1"


class W12(VOTableChangeWarning):

    message_template = (
        "'{}' element must have at least one of 'ID' or 'name' attributes"
    )
    default_args = ("x",)


class W13(VOTableSpecWarning):

    message_template = "'{}' is not a valid VOTable datatype, should be '{}'"
    default_args = ("x", "y")




class W15(VOTableSpecWarning):

    message_template = "{} element missing required 'name' attribute"
    default_args = ("x",)




class W17(VOTableSpecWarning):

    message_template = "{} element contains more than one DESCRIPTION element"
    default_args = ("x",)


class W18(VOTableSpecWarning):

    message_template = "TABLE specified nrows={}, but table contains {} rows"
    default_args = ("x", "y")


class W19(VOTableSpecWarning):

    message_template = (
        "The fields defined in the VOTable do not match those in the "
        + "embedded FITS file"
    )


class W20(VOTableSpecWarning):

    message_template = "No version number specified in file.  Assuming {}"
    default_args = ("1.1",)


class W21(UnimplementedWarning):

    message_template = (
        "astropy.io.votable is designed for VOTable version 1.1, 1.2, 1.3,"
        " and 1.4, but this file is {}"
    )
    default_args = ("x",)


class W22(VOTableSpecWarning):

    message_template = "The DEFINITIONS element is deprecated in VOTable 1.1.  Ignoring"


class W23(IOWarning):

    message_template = "Unable to update service information for '{}'"
    default_args = ("x",)


class W24(VOWarning, FutureWarning):

    message_template = (
        "The VO catalog database is for a later version of astropy.io.votable"
    )


class W25(IOWarning):

    message_template = "'{}' failed with: {}"
    default_args = ("service", "...")


class W26(VOTableSpecWarning):

    message_template = "'{}' inside '{}' added in VOTable {}"
    default_args = ("child", "parent", "X.X")


class W27(VOTableSpecWarning):

    message_template = "COOSYS deprecated in VOTable 1.2"


class W28(VOTableSpecWarning):

    message_template = "'{}' on '{}' added in VOTable {}"
    default_args = ("attribute", "element", "X.X")


class W29(VOTableSpecWarning):

    message_template = "Version specified in non-standard form '{}'"
    default_args = ("v1.0",)


class W30(VOTableSpecWarning):

    message_template = "Invalid literal for float '{}'.  Treating as empty."
    default_args = ("x",)


class W31(VOTableSpecWarning):

    message_template = "NaN given in an integral field without a specified null value"


class W32(VOTableSpecWarning):

    message_template = "Duplicate ID '{}' renamed to '{}' to ensure uniqueness"
    default_args = ("x", "x_2")


class W33(VOTableChangeWarning):

    message_template = "Column name '{}' renamed to '{}' to ensure uniqueness"
    default_args = ("x", "x_2")


class W34(VOTableSpecWarning):

    message_template = "'{}' is an invalid token for attribute '{}'"
    default_args = ("x", "y")


class W35(VOTableSpecWarning):

    message_template = "'{}' attribute required for INFO elements"
    default_args = ("x",)


class W36(VOTableSpecWarning):

    message_template = "null value '{}' does not match field datatype, setting to 0"
    default_args = ("x",)


class W37(UnimplementedWarning):

    message_template = "Unsupported data format '{}'"
    default_args = ("x",)


class W38(VOTableSpecWarning):

    message_template = "Inline binary data must be base64 encoded, got '{}'"
    default_args = ("x",)


class W39(VOTableSpecWarning):

    message_template = "Bit values can not be masked"


class W40(VOTableSpecWarning):

    message_template = "'cprojection' datatype repaired"


class W41(VOTableSpecWarning):

    message_template = (
        "An XML namespace is specified, but is incorrect.  Expected '{}', got '{}'"
    )
    default_args = ("x", "y")


class W42(VOTableSpecWarning):

    message_template = "No XML namespace specified"


class W43(VOTableSpecWarning):

    message_template = "{} ref='{}' which has not already been defined"
    default_args = ("element", "x")


class W44(VOTableSpecWarning):

    message_template = "VALUES element with ref attribute has content ('{}')"
    default_args = ("element",)


class W45(VOWarning, ValueError):

    message_template = "content-role attribute '{}' invalid"
    default_args = ("x",)


class W46(VOTableSpecWarning):

    message_template = "{} value is too long for specified length of {}"
    default_args = ("char or unicode", "x")


class W47(VOTableSpecWarning):

    message_template = "Missing arraysize indicates length 1"


class W48(VOTableSpecWarning):

    message_template = "Unknown attribute '{}' on {}"
    default_args = ("attribute", "element")


class W49(VOTableSpecWarning):

    message_template = "Empty cell illegal for integer fields."


class W50(VOTableSpecWarning):

    message_template = "Invalid unit string '{}'"
    default_args = ("x",)


class W51(VOTableSpecWarning):

    message_template = "Value '{}' is out of range for a {} integer field"
    default_args = ("x", "n-bit")


class W52(VOTableSpecWarning):

    message_template = (
        "The BINARY2 format was introduced in VOTable 1.3, but "
        "this file is declared as version '{}'"
    )
    default_args = ("1.2",)


class W53(VOTableSpecWarning):

    message_template = "VOTABLE element must contain at least one RESOURCE element."
    default_args = ()


class W54(VOTableSpecWarning):

    message_template = (
        "The TIMESYS element was introduced in VOTable 1.4, but "
        "this file is declared as version '{}'"
    )
    default_args = ("1.3",)


class W55(VOTableSpecWarning):

    message_template = (
        'FIELD ({}) has datatype="char" but contains non-ASCII value ({})'
    )
    default_args = ("", "")


class E01(VOWarning, ValueError):

    message_template = "Invalid size specifier '{}' for a {} field (in field '{}')"
    default_args = ("x", "char/unicode", "y")


class E02(VOWarning, ValueError):

    message_template = (
        "Incorrect number of elements in array. Expected multiple of {}, got {}"
    )
    default_args = ("x", "y")


class E03(VOWarning, ValueError):

    message_template = "'{}' does not parse as a complex number"
    default_args = ("x",)


class E04(VOWarning, ValueError):

    message_template = "Invalid bit value '{}'"
    default_args = ("x",)


class E05(VOWarning, ValueError):

    message_template = "Invalid boolean value '{}'"
    default_args = ("x",)


class E06(VOWarning, ValueError):

    message_template = "Unknown datatype '{}' on field '{}'"
    default_args = ("x", "y")




class E08(VOWarning, ValueError):

    message_template = "type must be 'legal' or 'actual', but is '{}'"
    default_args = ("x",)


class E09(VOWarning, ValueError):

    message_template = "'{}' must have a value attribute"
    default_args = ("x",)


class E10(VOWarning, ValueError):

    message_template = "'datatype' attribute required on all '{}' elements"
    default_args = ("FIELD",)


class E11(VOWarning, ValueError):

    message_template = "precision '{}' is invalid"
    default_args = ("x",)


class E12(VOWarning, ValueError):

    message_template = "width must be a positive integer, got '{}'"
    default_args = ("x",)


class E13(VOWarning, ValueError):

    message_template = "Invalid arraysize attribute '{}'"
    default_args = ("x",)


class E14(VOWarning, ValueError):

    message_template = "value attribute is required for all PARAM elements"


class E15(VOWarning, ValueError):

    message_template = "ID attribute is required for all COOSYS elements"


class E16(VOTableSpecWarning):

    message_template = "Invalid system attribute '{}'"
    default_args = ("x",)


class E17(VOWarning, ValueError):

    message_template = "extnum must be a positive integer"


class E18(VOWarning, ValueError):

    message_template = "type must be 'results' or 'meta', not '{}'"
    default_args = ("x",)


class E19(VOWarning, ValueError):

    message_template = "File does not appear to be a VOTABLE"


class E20(VOTableSpecError):

    message_template = "Data has more columns than are defined in the header ({})"
    default_args = ("x",)


class E21(VOWarning, ValueError):

    message_template = "Data has fewer columns ({}) than are defined in the header ({})"
    default_args = ("x", "y")


class E22(VOWarning, ValueError):

    message_template = "ID attribute is required for all TIMESYS elements"


class E23(VOTableSpecWarning):

    message_template = "Invalid timeorigin attribute '{}'"
    default_args = ("x",)


class E24(VOWarning, ValueError):

    message_template = (
        'Attempt to write non-ASCII value ({}) to FIELD ({}) which has datatype="char"'
    )
    default_args = ("", "")


class E25(VOTableSpecWarning):

    message_template = "No FIELDs are defined; DATA section will be ignored."


def _get_warning_and_exception_classes(prefix):
    classes = []
    for key, val in globals().items():
        if re.match(prefix + "[0-9]{2}", key):
            classes.append((key, val))
    classes.sort()
    return classes


def _build_doc_string():
    def generate_set(prefix):
        classes = _get_warning_and_exception_classes(prefix)

        out = io.StringIO()

        for name, cls in classes:
            out.write(f".. _{name}:\n\n")
            msg = f"{cls.__name__}: {cls.get_short_name()}"
            if not isinstance(msg, str):
                msg = msg.decode("utf-8")
            out.write(msg)
            out.write("\n")
            out.write("~" * len(msg))
            out.write("\n\n")
            doc = cls.__doc__
            if not isinstance(doc, str):
                doc = doc.decode("utf-8")
            out.write(dedent(doc))
            out.write("\n\n")

        return out.getvalue()

    warnings = generate_set("W")
    exceptions = generate_set("E")

    return {"warnings": warnings, "exceptions": exceptions}


if __doc__ is not None:
    __doc__ = __doc__.format(**_build_doc_string())

__all__.extend([x[0] for x in _get_warning_and_exception_classes("W")])
__all__.extend([x[0] for x in _get_warning_and_exception_classes("E")])
