
import re
import warnings

import numpy as np

from astropy.utils.exceptions import AstropyUserWarning

from . import conf
from .util import _is_int, _str_to_num, _words_group, translate
from .verify import VerifyError, VerifyWarning, _ErrList, _Verify

__all__ = ["Card", "Undefined"]


FIX_FP_TABLE = str.maketrans("de", "DE")
FIX_FP_TABLE2 = str.maketrans("dD", "eE")


CARD_LENGTH = 80
BLANK_CARD = " " * CARD_LENGTH
KEYWORD_LENGTH = 8

VALUE_INDICATOR = "= "
VALUE_INDICATOR_LEN = len(VALUE_INDICATOR)
HIERARCH_VALUE_INDICATOR = "="


class Undefined:

    def __init__(self):
        pass


UNDEFINED = Undefined()


class Card(_Verify):
    length = CARD_LENGTH
    """The length of a Card image; should always be 80 for valid FITS files."""

    _keywd_FSC_RE = re.compile(r"^[A-Z0-9_-]{0,%d}$" % KEYWORD_LENGTH)
    _keywd_hierarch_RE = re.compile(r"^(?:HIERARCH +)?(?:^[ -<>-~]+ ?)+$", re.I)

    _digits_FSC = r"(\.\d+|\d+(\.\d*)?)([DE][+-]?\d+)?"
    _digits_NFSC = r"(\.\d+|\d+(\.\d*)?) *([deDE] *[+-]? *\d+)?"
    _numr_FSC = r"[+-]?" + _digits_FSC
    _numr_NFSC = r"[+-]? *" + _digits_NFSC

    _number_FSC_RE = re.compile(rf"(?P<sign>[+-])?0*?(?P<digt>{_digits_FSC})")
    _number_NFSC_RE = re.compile(rf"(?P<sign>[+-])? *0*?(?P<digt>{_digits_NFSC})")

    _strg = r"\'(?P<strg>([ -~]+?|\'\'|) *?)\'(?=$|/| )"
    _comm_field = r"(?P<comm_field>(?P<sepr>/ *)(?P<comm>(.|\n)*))"
    _strg_comment_RE = re.compile(f"({_strg})? *{_comm_field}?")

    _ascii_text_re = re.compile(r"[ -~]*\Z")

    # fmt: off
    _value_FSC_RE = re.compile(
        r'(?P<valu_field> *'
            r'(?P<valu>'

                rf'{_strg}|'
                r'(?P<bool>[FT])|'
                r'(?P<numr>' + _numr_FSC + r')|'
                r'(?P<cplx>\( *'
                    r'(?P<real>' + _numr_FSC + r') *, *'
                    r'(?P<imag>' + _numr_FSC + r') *\))'
            r')? *)'
        r'(?P<comm_field>'
            r'(?P<sepr>/ *)'
            r'(?P<comm>[!-~][ -~]*)?'
        r')?$'
    )
    # fmt: on

    # fmt: off
    _value_NFSC_RE = re.compile(
        r'(?P<valu_field> *'
            r'(?P<valu>'
                rf'{_strg}|'
                r'(?P<bool>[FT])|'
                r'(?P<numr>' + _numr_NFSC + r')|'
                r'(?P<cplx>\( *'
                    r'(?P<real>' + _numr_NFSC + r') *, *'
                    r'(?P<imag>' + _numr_NFSC + r') *\))'
            fr')? *){_comm_field}?$'
    )
    # fmt: on

    _rvkc_identifier = r"[a-zA-Z_]\w*"
    _rvkc_field = _rvkc_identifier + r"(\.\d+)?"
    _rvkc_field_specifier_s = rf"{_rvkc_field}(\.{_rvkc_field})*"
    _rvkc_field_specifier_val = r"(?P<keyword>{}): +(?P<val>{})".format(
        _rvkc_field_specifier_s, _numr_FSC
    )
    _rvkc_keyword_val = rf"\'(?P<rawval>{_rvkc_field_specifier_val})\'"
    _rvkc_keyword_val_comm = rf" *{_rvkc_keyword_val} *(/ *(?P<comm>[ -~]*))?$"

    _rvkc_field_specifier_val_RE = re.compile(_rvkc_field_specifier_val + "$")

    _rvkc_keyword_name_RE = re.compile(
        r"(?P<keyword>{})\.(?P<field_specifier>{})$".format(
            _rvkc_identifier, _rvkc_field_specifier_s
        )
    )

    _rvkc_keyword_val_comm_RE = re.compile(_rvkc_keyword_val_comm)

    _commentary_keywords = {"", "COMMENT", "HISTORY", "END"}
    _special_keywords = _commentary_keywords.union(["CONTINUE"])

    _value_indicator = VALUE_INDICATOR

    def __init__(self, keyword=None, value=None, comment=None, **kwargs):
        if keyword is None and "key" in kwargs:
            keyword = kwargs["key"]

        self._keyword = None
        self._value = None
        self._comment = None
        self._valuestring = None
        self._image = None

        self._verified = True

        self._hierarch = False

        self._invalid = False

        self._field_specifier = None

        self._rawkeyword = None
        self._rawvalue = None

        if not (
            keyword is not None
            and value is not None
            and self._check_if_rvkc(keyword, value)
        ):
            if keyword is not None:
                self.keyword = keyword
            if value is not None:
                self.value = value

        if comment is not None:
            self.comment = comment

        self._modified = False
        self._valuemodified = False

    def __repr__(self):
        return repr((self.keyword, self.value, self.comment))

    def __str__(self):
        return self.image

    def __len__(self):
        return 3

    def __getitem__(self, index):
        return (self.keyword, self.value, self.comment)[index]

    @property
    def keyword(self):
        if self._keyword is not None:
            return self._keyword
        elif self._image:
            self._keyword = self._parse_keyword()
            return self._keyword
        else:
            self.keyword = ""
            return ""

    @keyword.setter
    def keyword(self, keyword):
        if self._keyword is not None:
            raise AttributeError("Once set, the Card keyword may not be modified")
        elif isinstance(keyword, str):
            keyword = keyword.rstrip()
            keyword_upper = keyword.upper()
            if len(keyword) <= KEYWORD_LENGTH and self._keywd_FSC_RE.match(
                keyword_upper
            ):
                if keyword_upper == "END":
                    raise ValueError("Keyword 'END' not allowed.")
                keyword = keyword_upper
            elif self._keywd_hierarch_RE.match(keyword):
                self._hierarch = True
                self._value_indicator = HIERARCH_VALUE_INDICATOR

                if keyword_upper[:9] == "HIERARCH ":
                    keyword = keyword[9:].strip()
                else:
                    warnings.warn(
                        "Keyword name {!r} is greater than 8 characters or "
                        "contains characters not allowed by the FITS "
                        "standard; a HIERARCH card will be created.".format(keyword),
                        VerifyWarning,
                    )
            else:
                raise ValueError(f"Illegal keyword name: {keyword!r}.")
            self._keyword = keyword
            self._modified = True
        else:
            raise ValueError(f"Keyword name {keyword!r} is not a string.")

    @property
    def value(self):
        if self.field_specifier:
            return float(self._value)

        if self._value is not None:
            value = self._value
        elif self._valuestring is not None or self._image:
            value = self._value = self._parse_value()
        else:
            if self._keyword == "":
                self._value = value = ""
            else:
                self._value = value = UNDEFINED

        if conf.strip_header_whitespace and isinstance(value, str):
            value = value.rstrip()

        return value

    @value.setter
    def value(self, value):
        if self._invalid:
            raise ValueError(
                "The value of invalid/unparsable cards cannot set.  Either "
                "delete this card from the header or replace it."
            )

        if value is None:
            value = UNDEFINED

        try:
            oldvalue = self.value
        except VerifyError:
            oldvalue = self._value

        if oldvalue is None:
            oldvalue = UNDEFINED

        if not isinstance(
            value,
            (
                str,
                int,
                float,
                complex,
                bool,
                Undefined,
                np.floating,
                np.integer,
                np.complexfloating,
                np.bool_,
            ),
        ):
            raise ValueError(f"Illegal value: {value!r}.")

        if isinstance(value, (float, np.float32)) and (
            np.isnan(value) or np.isinf(value)
        ):
            raise ValueError(
                f"Floating point {value!r} values are not allowed in FITS headers."
            )

        elif isinstance(value, str):
            m = self._ascii_text_re.match(value)
            if not m:
                raise ValueError(
                    "FITS header values must contain standard printable ASCII "
                    "characters; {!r} contains characters not representable in "
                    "ASCII or non-printable characters.".format(value)
                )
        elif isinstance(value, np.bool_):
            value = bool(value)

        if conf.strip_header_whitespace and (
            isinstance(oldvalue, str) and isinstance(value, str)
        ):
            different = oldvalue.rstrip() != value.rstrip()
        elif isinstance(oldvalue, bool) or isinstance(value, bool):
            different = oldvalue is not value
        else:
            different = oldvalue != value or not isinstance(value, type(oldvalue))

        if different:
            self._value = value
            self._rawvalue = None
            self._modified = True
            self._valuestring = None
            self._valuemodified = True
            if self.field_specifier:
                try:
                    self._value = _int_or_float(self._value)
                except ValueError:
                    raise ValueError(f"value {self._value} is not a float")

    @value.deleter
    def value(self):
        if self._invalid:
            raise ValueError(
                "The value of invalid/unparsable cards cannot deleted.  "
                "Either delete this card from the header or replace it."
            )

        if not self.field_specifier:
            self.value = ""
        else:
            raise AttributeError(
                "Values cannot be deleted from record-valued keyword cards"
            )

    @property
    def rawkeyword(self):
        if self._rawkeyword is not None:
            return self._rawkeyword
        elif self.field_specifier is not None:
            self._rawkeyword = self.keyword.split(".", 1)[0]
            return self._rawkeyword
        else:
            return self.keyword

    @property
    def rawvalue(self):
        if self._rawvalue is not None:
            return self._rawvalue
        elif self.field_specifier is not None:
            self._rawvalue = f"{self.field_specifier}: {self.value}"
            return self._rawvalue
        else:
            return self.value

    @property
    def comment(self):
        if self._comment is not None:
            return self._comment
        elif self._image:
            self._comment = self._parse_comment()
            return self._comment
        else:
            self._comment = ""
            return ""

    @comment.setter
    def comment(self, comment):
        if self._invalid:
            raise ValueError(
                "The comment of invalid/unparsable cards cannot set.  Either "
                "delete this card from the header or replace it."
            )

        if comment is None:
            comment = ""

        if isinstance(comment, str):
            m = self._ascii_text_re.match(comment)
            if not m:
                raise ValueError(
                    "FITS header comments must contain standard printable "
                    f"ASCII characters; {comment!r} contains characters not "
                    "representable in ASCII or non-printable characters."
                )

        try:
            oldcomment = self.comment
        except VerifyError:
            oldcomment = self._comment

        if oldcomment is None:
            oldcomment = ""
        if comment != oldcomment:
            self._comment = comment
            self._modified = True

    @comment.deleter
    def comment(self):
        if self._invalid:
            raise ValueError(
                "The comment of invalid/unparsable cards cannot deleted.  "
                "Either delete this card from the header or replace it."
            )

        self.comment = ""

    @property
    def field_specifier(self):
        if self.keyword:
            return self._field_specifier
        else:
            return None

    @field_specifier.setter
    def field_specifier(self, field_specifier):
        if not field_specifier:
            raise ValueError(
                "The field-specifier may not be blank in record-valued keyword cards."
            )
        elif not self.field_specifier:
            raise AttributeError(
                "Cannot coerce cards to be record-valued keyword cards by "
                "setting the field_specifier attribute"
            )
        elif field_specifier != self.field_specifier:
            self._field_specifier = field_specifier
            keyword = self._keyword.split(".", 1)[0]
            self._keyword = ".".join([keyword, field_specifier])
            self._modified = True

    @field_specifier.deleter
    def field_specifier(self):
        raise AttributeError(
            "The field_specifier attribute may not be "
            "deleted from record-valued keyword cards."
        )

    @property
    def image(self):
        if self._image and not self._verified:
            self.verify("fix+warn")
        if self._image is None or self._modified:
            self._image = self._format_image()
        return self._image

    @property
    def is_blank(self):
        if not self._verified:
            return self._image == BLANK_CARD

        return (
            not self.keyword
            and (isinstance(self.value, str) and not self.value)
            and not self.comment
        )

    @classmethod
    def fromstring(cls, image):
        card = cls()
        if isinstance(image, bytes):
            image = image.decode("latin1")

        card._image = _pad(image)
        card._verified = False
        return card

    @classmethod
    def normalize_keyword(cls, keyword):
        if len(keyword) <= KEYWORD_LENGTH and cls._keywd_FSC_RE.match(keyword):
            return keyword

        match = cls._rvkc_keyword_name_RE.match(keyword)

        if match:
            return ".".join(
                (match.group("keyword").strip().upper(), match.group("field_specifier"))
            )
        elif len(keyword) > 9 and keyword[:9].upper() == "HIERARCH ":
            return keyword[9:].strip().upper()
        else:
            return keyword.strip().upper()

    def _check_if_rvkc(self, *args):
        if not conf.enable_record_valued_keyword_cards:
            return False

        if len(args) == 1:
            return self._check_if_rvkc_image(*args)
        elif len(args) == 2:
            keyword, value = args
            if not isinstance(keyword, str):
                return False
            if keyword in self._commentary_keywords:
                return False
            match = self._rvkc_keyword_name_RE.match(keyword)
            if match and isinstance(value, (int, float)):
                self._init_rvkc(
                    match.group("keyword"), match.group("field_specifier"), None, value
                )
                return True

            if isinstance(value, str) and value.find(": ") > 0:
                match = self._rvkc_field_specifier_val_RE.match(value)
                if match and self._keywd_FSC_RE.match(keyword):
                    self._init_rvkc(
                        keyword, match.group("keyword"), value, match.group("val")
                    )
                    return True

    def _check_if_rvkc_image(self, *args):
        if len(args) == 1:
            image = args[0]
            eq_idx = image.find(VALUE_INDICATOR)
            if eq_idx < 0 or eq_idx > 9:
                return False
            keyword = image[:eq_idx]
            rest = image[eq_idx + VALUE_INDICATOR_LEN :]
        else:
            keyword, rest = args

        rest = rest.lstrip()

        if not rest or rest[0] != "'" or rest.find(": ") < 2:
            return False

        match = self._rvkc_keyword_val_comm_RE.match(rest)
        if match:
            self._init_rvkc(
                keyword,
                match.group("keyword"),
                match.group("rawval"),
                match.group("val"),
            )
            return True

    def _init_rvkc(self, keyword, field_specifier, field, value):
        keyword_upper = keyword.upper()
        self._keyword = ".".join((keyword_upper, field_specifier))
        self._rawkeyword = keyword_upper
        self._field_specifier = field_specifier
        self._value = _int_or_float(value)
        self._rawvalue = field

    def _parse_keyword(self):
        keyword = self._image[:KEYWORD_LENGTH].strip()
        keyword_upper = keyword.upper()

        if keyword_upper in self._special_keywords:
            return keyword_upper
        elif (
            keyword_upper == "HIERARCH"
            and self._image[8] == " "
            and HIERARCH_VALUE_INDICATOR in self._image
        ):
            self._hierarch = True
            self._value_indicator = HIERARCH_VALUE_INDICATOR
            keyword = self._image.split(HIERARCH_VALUE_INDICATOR, 1)[0][9:]
            return keyword.strip()
        else:
            val_ind_idx = self._image.find(VALUE_INDICATOR)
            if 0 <= val_ind_idx <= KEYWORD_LENGTH:
                if val_ind_idx < KEYWORD_LENGTH:
                    keyword = keyword[:val_ind_idx]
                    keyword_upper = keyword_upper[:val_ind_idx]

                rest = self._image[val_ind_idx + VALUE_INDICATOR_LEN :]

                if self._check_if_rvkc_image(keyword, rest):
                    return self._keyword

                return keyword_upper
            else:
                warnings.warn(
                    "The following header keyword is invalid or follows an "
                    "unrecognized non-standard convention:\n{}".format(self._image),
                    AstropyUserWarning,
                )
                self._invalid = True
                return keyword

    def _parse_value(self):
        if self.keyword.upper() in self._commentary_keywords or self._invalid:
            return self._image[KEYWORD_LENGTH:].rstrip()

        if self._check_if_rvkc(self._image):
            return self._value

        m = self._value_NFSC_RE.match(self._split()[1])

        if m is None:
            raise VerifyError(
                f"Unparsable card ({self.keyword}), fix it first with .verify('fix')."
            )

        if m.group("bool") is not None:
            value = m.group("bool") == "T"
        elif m.group("strg") is not None:
            value = re.sub("''", "'", m.group("strg"))
        elif m.group("numr") is not None:
            numr = self._number_NFSC_RE.match(m.group("numr"))
            digt = translate(numr.group("digt"), FIX_FP_TABLE2, " ")
            if numr.group("sign") is None:
                sign = ""
            else:
                sign = numr.group("sign")
            value = _str_to_num(sign + digt)

        elif m.group("cplx") is not None:
            real = self._number_NFSC_RE.match(m.group("real"))
            rdigt = translate(real.group("digt"), FIX_FP_TABLE2, " ")
            if real.group("sign") is None:
                rsign = ""
            else:
                rsign = real.group("sign")
            value = _str_to_num(rsign + rdigt)
            imag = self._number_NFSC_RE.match(m.group("imag"))
            idigt = translate(imag.group("digt"), FIX_FP_TABLE2, " ")
            if imag.group("sign") is None:
                isign = ""
            else:
                isign = imag.group("sign")
            value += _str_to_num(isign + idigt) * 1j
        else:
            value = UNDEFINED

        if not self._valuestring:
            self._valuestring = m.group("valu")
        return value

    def _parse_comment(self):
        if self.keyword in Card._commentary_keywords or self._invalid:
            return ""

        valuecomment = self._split()[1]
        m = self._value_NFSC_RE.match(valuecomment)
        comment = ""
        if m is not None:
            if m.group("comm"):
                comment = m.group("comm").rstrip()
        elif "/" in valuecomment:
            comment = valuecomment.split("/", 1)[1].strip()

        return comment

    def _split(self):
        if self._image is not None:
            image = self._image
        else:
            image = self.image

        if len(self._image) > self.length:
            values = []
            comments = []
            keyword = None
            for card in self._itersubcards():
                kw, vc = card._split()
                if keyword is None:
                    keyword = kw

                if keyword in self._commentary_keywords:
                    values.append(vc)
                    continue

                m = self._strg_comment_RE.match(vc)
                if not m:
                    return kw, vc

                value = m.group("strg") or ""
                value = value.rstrip().replace("''", "'")
                if value and value[-1] == "&":
                    value = value[:-1]
                values.append(value)
                comment = m.group("comm")
                if comment:
                    comments.append(comment.rstrip())

            if keyword in self._commentary_keywords:
                valuecomment = "".join(values)
            else:
                valuecomment = f"'{''.join(values)}' / {' '.join(comments)}"
            return keyword, valuecomment

        if self.keyword in self._special_keywords:
            keyword, valuecomment = image.split(" ", 1)
        else:
            try:
                delim_index = image.index(self._value_indicator)
            except ValueError:
                delim_index = None

            if delim_index is None:
                keyword = image[:KEYWORD_LENGTH]
                valuecomment = image[KEYWORD_LENGTH:]
            elif delim_index > 10 and image[:9] != "HIERARCH ":
                keyword = image[:8]
                valuecomment = image[8:]
            else:
                keyword, valuecomment = image.split(self._value_indicator, 1)
        return keyword.strip(), valuecomment.strip()

    def _fix_keyword(self):
        if self.field_specifier:
            keyword, field_specifier = self._keyword.split(".", 1)
            self._keyword = ".".join([keyword.upper(), field_specifier])
        else:
            self._keyword = self._keyword.upper()
        self._modified = True

    def _fix_value(self):
        value = None
        keyword, valuecomment = self._split()
        m = self._value_NFSC_RE.match(valuecomment)

        if m is None:
            try:
                value, comment = valuecomment.split("/", 1)
                self.value = value.strip()
                self.comment = comment.strip()
            except (ValueError, IndexError):
                self.value = valuecomment
            self._valuestring = self._value
            return
        elif m.group("numr") is not None:
            numr = self._number_NFSC_RE.match(m.group("numr"))
            value = translate(numr.group("digt"), FIX_FP_TABLE, " ")
            if numr.group("sign") is not None:
                value = numr.group("sign") + value

        elif m.group("cplx") is not None:
            real = self._number_NFSC_RE.match(m.group("real"))
            rdigt = translate(real.group("digt"), FIX_FP_TABLE, " ")
            if real.group("sign") is not None:
                rdigt = real.group("sign") + rdigt

            imag = self._number_NFSC_RE.match(m.group("imag"))
            idigt = translate(imag.group("digt"), FIX_FP_TABLE, " ")
            if imag.group("sign") is not None:
                idigt = imag.group("sign") + idigt
            value = f"({rdigt}, {idigt})"
        self._valuestring = value
        self._modified = True

    def _format_keyword(self):
        if self.keyword:
            if self.field_specifier:
                keyword = self.keyword.split(".", 1)[0]
                return "{:{len}}".format(keyword, len=KEYWORD_LENGTH)
            elif self._hierarch:
                return f"HIERARCH {self.keyword} "
            else:
                return "{:{len}}".format(self.keyword, len=KEYWORD_LENGTH)
        else:
            return " " * KEYWORD_LENGTH

    def _format_value(self):
        float_types = (float, np.floating, complex, np.complexfloating)

        value = self.value
        value = self._value

        if self.keyword in self._commentary_keywords:
            value = str(value)
        elif (
            self._valuestring
            and not self._valuemodified
            and isinstance(self.value, float_types)
        ):
            value = f"{self._valuestring:>20}"
        elif self.field_specifier:
            value = _format_value(self._value).strip()
            value = f"'{self.field_specifier}: {value}'"
        else:
            value = _format_value(value)

        if not self.field_specifier and len(self.keyword) > KEYWORD_LENGTH:
            value = value.strip()

        return value

    def _format_comment(self):
        if not self.comment:
            return ""
        else:
            return f" / {self._comment}"

    def _format_image(self):
        keyword = self._format_keyword()

        value = self._format_value()
        is_commentary = keyword.strip() in self._commentary_keywords
        if is_commentary:
            comment = ""
        else:
            comment = self._format_comment()

        delimiter = VALUE_INDICATOR
        if is_commentary:
            delimiter = ""

        output = "".join([keyword, delimiter, value, comment])

        keywordvalue_length = len(keyword) + len(delimiter) + len(value)
        if keywordvalue_length > self.length and keyword.startswith("HIERARCH"):
            if keywordvalue_length == self.length + 1 and keyword[-1] == " ":
                output = "".join([keyword[:-1], delimiter, value, comment])
            else:
                raise ValueError(
                    f"The header keyword {self.keyword!r} with its value is too long"
                )

        if len(output) <= self.length:
            output = f"{output:80}"
        else:
            if isinstance(self.value, str) and len(value) > (self.length - 10):
                output = self._format_long_image()
            else:
                warnings.warn(
                    "Card is too long, comment will be truncated.", VerifyWarning
                )
                output = output[: Card.length]
        return output

    def _format_long_image(self):
        if self.keyword in Card._commentary_keywords:
            return self._format_long_commentary_image()

        value_length = 67
        comment_length = 64
        output = []

        value = self._value.replace("'", "''")
        words = _words_group(value, value_length)
        for idx, word in enumerate(words):
            if idx == 0:
                headstr = "{:{len}}= ".format(self.keyword, len=KEYWORD_LENGTH)
            else:
                headstr = "CONTINUE  "

            if not self.comment and idx == len(words) - 1:
                value_format = "'{}'"
            else:
                value_format = "'{}&'"

            value = value_format.format(word)

            output.append(f"{headstr + value:80}")

        comment_format = "{}"

        if self.comment:
            words = _words_group(self.comment, comment_length)
            for idx, word in enumerate(words):
                if idx == len(words) - 1:
                    headstr = "CONTINUE  '' / "
                else:
                    headstr = "CONTINUE  '&' / "

                comment = headstr + comment_format.format(word)
                output.append(f"{comment:80}")

        return "".join(output)

    def _format_long_commentary_image(self):
        maxlen = Card.length - KEYWORD_LENGTH
        value = self._format_value()
        output = []
        idx = 0
        while idx < len(value):
            output.append(str(Card(self.keyword, value[idx : idx + maxlen])))
            idx += maxlen
        return "".join(output)

    def _verify(self, option="warn"):
        errs = []
        fix_text = f"Fixed {self.keyword!r} card to meet the FITS standard."

        if self._invalid:
            return _ErrList(errs)

        if self.keyword not in self._commentary_keywords and (
            self._image
            and self._image[:9].upper() != "HIERARCH "
            and self._image.find("=") != 8
        ):
            errs.append(
                dict(
                    err_text=(
                        "Card {!r} is not FITS standard (equal sign not "
                        "at column 8).".format(self.keyword)
                    ),
                    fix_text=fix_text,
                    fix=self._fix_value,
                )
            )

        if (self._image and self._image[:8].upper() == "HIERARCH") or self._hierarch:
            pass
        else:
            if self._image:
                keyword = self._split()[0]
                if keyword != keyword.upper():
                    errs.append(
                        dict(
                            err_text=f"Card keyword {keyword!r} is not upper case.",
                            fix_text=fix_text,
                            fix=self._fix_keyword,
                        )
                    )

            keyword = self.keyword
            if self.field_specifier:
                keyword = keyword.split(".", 1)[0]

            if not self._keywd_FSC_RE.match(keyword):
                errs.append(
                    dict(err_text=f"Illegal keyword name {keyword!r}", fixable=False)
                )

        keyword, valuecomment = self._split()
        if self.keyword in self._commentary_keywords:
            if not self._ascii_text_re.match(valuecomment):
                errs.append(
                    dict(
                        err_text=(
                            f"Unprintable string {valuecomment!r}; commentary "
                            "cards may only contain printable ASCII characters"
                        ),
                        fixable=False,
                    )
                )
        else:
            if not self._valuemodified:
                m = self._value_FSC_RE.match(valuecomment)
                if m is None:
                    errs.append(
                        dict(
                            err_text=(
                                f"Card {self.keyword!r} is not FITS standard "
                                f"(invalid value string: {valuecomment!r})."
                            ),
                            fix_text=fix_text,
                            fix=self._fix_value,
                        )
                    )

        m = self._value_NFSC_RE.match(valuecomment)
        if m is not None:
            comment = m.group("comm")
            if comment is not None:
                if not self._ascii_text_re.match(comment):
                    errs.append(
                        dict(
                            err_text=(
                                f"Unprintable string {comment!r}; header comments "
                                "may only contain printable ASCII characters"
                            ),
                            fixable=False,
                        )
                    )

        errs = _ErrList([self.run_option(option, **err) for err in errs])
        self._verified = True
        return errs

    def _itersubcards(self):
        ncards = len(self._image) // Card.length

        for idx in range(0, Card.length * ncards, Card.length):
            card = Card.fromstring(self._image[idx : idx + Card.length])
            if idx > 0 and card.keyword.upper() not in self._special_keywords:
                raise VerifyError(
                    "Long card images must have CONTINUE cards after "
                    "the first card or have commentary keywords like "
                    "HISTORY or COMMENT."
                )

            if not isinstance(card.value, str):
                raise VerifyError("CONTINUE cards must have string values.")

            yield card


def _int_or_float(s):
    if isinstance(s, float):
        return s

    try:
        return int(s)
    except (ValueError, TypeError):
        try:
            return float(s)
        except (ValueError, TypeError) as e:
            raise ValueError(str(e))


def _format_value(value):
    if isinstance(value, str):
        if value == "":
            return "''"
        else:
            exp_val_str = value.replace("'", "''")
            val_str = f"'{exp_val_str:8}'"
            return f"{val_str:20}"

    elif isinstance(value, (bool, np.bool_)):
        return f"{repr(value)[0]:>20}"

    elif _is_int(value):
        return f"{value:>20d}"

    elif isinstance(value, (float, np.floating)):
        return f"{_format_float(value):>20}"

    elif isinstance(value, (complex, np.complexfloating)):
        val_str = f"({_format_float(value.real)}, {_format_float(value.imag)})"
        return f"{val_str:>20}"

    elif isinstance(value, Undefined):
        return ""
    else:
        return ""


def _format_float(value):
    value_str = str(value).replace("e", "E")

    if (str_len := len(value_str)) > 20:
        idx = value_str.find("E")
        if idx < 0:
            value_str = value_str[:20]
        else:
            value_str = value_str[: 20 - (str_len - idx)] + value_str[idx:]

    return value_str


def _pad(input):
    _len = len(input)
    if _len == Card.length:
        return input
    elif _len > Card.length:
        strlen = _len % Card.length
        if strlen == 0:
            return input
        else:
            return input + " " * (Card.length - strlen)

    else:
        strlen = _len % Card.length
        return input + " " * (Card.length - strlen)
