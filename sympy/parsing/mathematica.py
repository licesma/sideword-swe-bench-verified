from typing import Any, Dict as tDict, Tuple as tTuple

from itertools import product
import re
from sympy.core.sympify import sympify


def mathematica(s, additional_translations=None):
    '''
    Users can add their own translation dictionary.
    variable-length argument needs '*' character.

    Examples
    ========

    >>> from sympy.parsing.mathematica import mathematica
    >>> mathematica('Log3[9]', {'Log3[x]':'log(x,3)'})
    2
    >>> mathematica('F[7,5,3]', {'F[*x]':'Max(*x)*Min(*x)'})
    21

    '''

    parser = MathematicaParser(additional_translations)
    return sympify(parser.parse(s))


def _deco(cls):
    cls._initialize_class()
    return cls


@_deco
class MathematicaParser:

    CORRESPONDENCES = {
        'Sqrt[x]': 'sqrt(x)',
        'Exp[x]': 'exp(x)',
        'Log[x]': 'log(x)',
        'Log[x,y]': 'log(y,x)',
        'Log2[x]': 'log(x,2)',
        'Log10[x]': 'log(x,10)',
        'Mod[x,y]': 'Mod(x,y)',
        'Max[*x]': 'Max(*x)',
        'Min[*x]': 'Min(*x)',
        'Pochhammer[x,y]':'rf(x,y)',
        'ArcTan[x,y]':'atan2(y,x)',
        'ExpIntegralEi[x]': 'Ei(x)',
        'SinIntegral[x]': 'Si(x)',
        'CosIntegral[x]': 'Ci(x)',
        'AiryAi[x]': 'airyai(x)',
        'AiryAiPrime[x]': 'airyaiprime(x)',
        'AiryBi[x]' :'airybi(x)',
        'AiryBiPrime[x]' :'airybiprime(x)',
        'LogIntegral[x]':' li(x)',
        'PrimePi[x]': 'primepi(x)',
        'Prime[x]': 'prime(x)',
        'PrimeQ[x]': 'isprime(x)'
    }

    for arc, tri, h in product(('', 'Arc'), (
            'Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc'), ('', 'h')):
        fm = arc + tri + h + '[x]'
        if arc:
            fs = 'a' + tri.lower() + h + '(x)'
        else:
            fs = tri.lower() + h + '(x)'
        CORRESPONDENCES.update({fm: fs})

    REPLACEMENTS = {
        ' ': '',
        '^': '**',
        '{': '[',
        '}': ']',
    }

    RULES = {
        'whitespace': (
            re.compile(r'''
                (?<=[a-zA-Z\d])     # a letter or a number
                \                   # a whitespace
                (?=[a-zA-Z\d])      # a letter or a number
                ''', re.VERBOSE),
            '*'),

        'add*_1': (
            re.compile(r'''
                (?<=[])\d])         # ], ) or a number
                                    # ''
                (?=[(a-zA-Z])       # ( or a single letter
                ''', re.VERBOSE),
            '*'),

        'add*_2': (
            re.compile(r'''
                (?<=[a-zA-Z])       # a letter
                \(                  # ( as a character
                (?=.)               # any characters
                ''', re.VERBOSE),
            '*('),

        'Pi': (
            re.compile(r'''
                (?:
                \A|(?<=[^a-zA-Z])
                )
                Pi                  # 'Pi' is 3.14159... in Mathematica
                (?=[^a-zA-Z])
                ''', re.VERBOSE),
            'pi'),
    }

    FM_PATTERN = re.compile(r'''
                (?:
                \A|(?<=[^a-zA-Z])   # at the top or a non-letter
                )
                [A-Z][a-zA-Z\d]*    # Function
                (?=\[)              # [ as a character
                ''', re.VERBOSE)

    ARG_MTRX_PATTERN = re.compile(r'''
                \{.*\}
                ''', re.VERBOSE)

    ARGS_PATTERN_TEMPLATE = r'''
                (?:
                \A|(?<=[^a-zA-Z])
                )
                {arguments}         # model argument like x, y,...
                (?=[^a-zA-Z])
                '''

    TRANSLATIONS = {}  # type: tDict[tTuple[str, int], tDict[str, Any]]

    cache_original = {}  # type: tDict[tTuple[str, int], tDict[str, Any]]

    cache_compiled = {}  # type: tDict[tTuple[str, int], tDict[str, Any]]

    @classmethod
    def _initialize_class(cls):
        d = cls._compile_dictionary(cls.CORRESPONDENCES)
        cls.TRANSLATIONS.update(d)

    def __init__(self, additional_translations=None):
        self.translations = {}

        self.translations.update(self.TRANSLATIONS)

        if additional_translations is None:
            additional_translations = {}

        if self.__class__.cache_original != additional_translations:
            if not isinstance(additional_translations, dict):
                raise ValueError('The argument must be dict type')

            d = self._compile_dictionary(additional_translations)

            self.__class__.cache_original = additional_translations
            self.__class__.cache_compiled = d

        self.translations.update(self.__class__.cache_compiled)

    @classmethod
    def _compile_dictionary(cls, dic):
        d = {}

        for fm, fs in dic.items():
            cls._check_input(fm)
            cls._check_input(fs)

            fm = cls._apply_rules(fm, 'whitespace')
            fs = cls._apply_rules(fs, 'whitespace')

            fm = cls._replace(fm, ' ')
            fs = cls._replace(fs, ' ')

            m = cls.FM_PATTERN.search(fm)

            if m is None:
                err = "'{f}' function form is invalid.".format(f=fm)
                raise ValueError(err)

            fm_name = m.group()

            args, end = cls._get_args(m)

            if m.start() != 0 or end != len(fm):
                err = "'{f}' function form is invalid.".format(f=fm)
                raise ValueError(err)

            if args[-1][0] == '*':
                key_arg = '*'
            else:
                key_arg = len(args)

            key = (fm_name, key_arg)

            re_args = [x if x[0] != '*' else '\\' + x for x in args]

            xyz = '(?:(' + '|'.join(re_args) + '))'

            patStr = cls.ARGS_PATTERN_TEMPLATE.format(arguments=xyz)

            pat = re.compile(patStr, re.VERBOSE)

            d[key] = {}
            d[key]['fs'] = fs
            d[key]['args'] = args
            d[key]['pat'] = pat

        return d

    def _convert_function(self, s):

        pat = self.FM_PATTERN

        scanned = ''
        cur = 0
        while True:
            m = pat.search(s)

            if m is None:
                scanned += s
                break

            fm = m.group()

            args, end = self._get_args(m)

            bgn = m.start()

            s = self._convert_one_function(s, fm, args, bgn, end)

            cur = bgn

            scanned += s[:cur]

            s = s[cur:]

        return scanned

    def _convert_one_function(self, s, fm, args, bgn, end):
        if (fm, len(args)) in self.translations:
            key = (fm, len(args))

            x_args = self.translations[key]['args']

            d = {k: v for k, v in zip(x_args, args)}

        elif (fm, '*') in self.translations:
            key = (fm, '*')

            x_args = self.translations[key]['args']

            d = {}
            for i, x in enumerate(x_args):
                if x[0] == '*':
                    d[x] = ','.join(args[i:])
                    break
                d[x] = args[i]

        else:
            err = "'{f}' is out of the whitelist.".format(f=fm)
            raise ValueError(err)

        template = self.translations[key]['fs']

        pat = self.translations[key]['pat']

        scanned = ''
        cur = 0
        while True:
            m = pat.search(template)

            if m is None:
                scanned += template
                break

            x = m.group()

            xbgn = m.start()

            scanned += template[:xbgn] + d[x]

            cur = m.end()

            template = template[cur:]

        s = s[:bgn] + scanned + s[end:]

        return s

    @classmethod
    def _get_args(cls, m):

        s = m.string
        anc = m.end() + 1
        square, curly = [], []
        args = []

        cur = anc
        for i, c in enumerate(s[anc:], anc):
            if c == ',' and (not square) and (not curly):
                args.append(s[cur:i])
                cur = i + 1

            if c == '{':
                curly.append(c)
            elif c == '}':
                curly.pop()

            if c == '[':
                square.append(c)
            elif c == ']':
                if square:
                    square.pop()
                else:
                    args.append(s[cur:i])
                    break

        func_end = i + 1

        return args, func_end

    @classmethod
    def _replace(cls, s, bef):
        aft = cls.REPLACEMENTS[bef]
        s = s.replace(bef, aft)
        return s

    @classmethod
    def _apply_rules(cls, s, bef):
        pat, aft = cls.RULES[bef]
        return pat.sub(aft, s)

    @classmethod
    def _check_input(cls, s):
        for bracket in (('[', ']'), ('{', '}'), ('(', ')')):
            if s.count(bracket[0]) != s.count(bracket[1]):
                err = "'{f}' function form is invalid.".format(f=s)
                raise ValueError(err)

        if '{' in s:
            err = "Currently list is not supported."
            raise ValueError(err)

    def parse(self, s):
        self._check_input(s)

        s = self._apply_rules(s, 'whitespace')

        s = self._replace(s, ' ')

        s = self._apply_rules(s, 'add*_1')
        s = self._apply_rules(s, 'add*_2')

        s = self._convert_function(s)

        s = self._replace(s, '^')

        s = self._apply_rules(s, 'Pi')


        return s
