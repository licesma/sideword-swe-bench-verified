---
style: plain
---

## EMPTY_VALUES {lead}
These values, if given to validate(), will trigger the self.required check.

## RegexValidator.__call__ {doc}

        Validate that the input contains (or does *not* contain, if
        inverse_match is True) a match for the regular expression.
        

## URLValidator.ul {trail}
Unicode letters range (must not be a raw string).

## URLValidator.ipv4_re {lead}
IP patterns

## URLValidator.ipv6_re {trail}
(simple regex, validated later)

## URLValidator.hostname_re {lead}
Host patterns

## URLValidator.domain_re {lead}
Max length for domain name labels is 63 characters per RFC 1034 sec. 3.1

## URLValidator.tld_re {lead~1}
dot

## URLValidator.tld_re {lead~2}
can't start with a dash

## URLValidator.tld_re {lead~3}
domain label

## URLValidator.tld_re {lead~4}
or punycode label

## URLValidator.tld_re {lead~5}
can't end with a dash

## URLValidator.tld_re {lead~6}
may have a trailing dot

## URLValidator.regex#arg:r'^(?:[a-z0-9.+-]*)://' r'(?:[^\s:@/]+(?::[^\s:@/]*)?@)?' r'(?:' + ipv4_re + '|' + ipv6_re + '|' + host_re + ')' r'(?::\d{1,5})?' r'(?:[/?#][^\s]*)?' r'\Z' {lead~1}
scheme is validated separately

## URLValidator.regex#arg:r'^(?:[a-z0-9.+-]*)://' r'(?:[^\s:@/]+(?::[^\s:@/]*)?@)?' r'(?:' + ipv4_re + '|' + ipv6_re + '|' + host_re + ')' r'(?::\d{1,5})?' r'(?:[/?#][^\s]*)?' r'\Z' {lead~2}
user:pass authentication

## URLValidator.regex#arg:r'^(?:[a-z0-9.+-]*)://' r'(?:[^\s:@/]+(?::[^\s:@/]*)?@)?' r'(?:' + ipv4_re + '|' + ipv6_re + '|' + host_re + ')' r'(?::\d{1,5})?' r'(?:[/?#][^\s]*)?' r'\Z' {lead~3}
port

## URLValidator.regex#arg:r'^(?:[a-z0-9.+-]*)://' r'(?:[^\s:@/]+(?::[^\s:@/]*)?@)?' r'(?:' + ipv4_re + '|' + ipv6_re + '|' + host_re + ')' r'(?::\d{1,5})?' r'(?:[/?#][^\s]*)?' r'\Z' {lead~4}
resource path

## URLValidator.__call__#assign:scheme {lead}
Check if the scheme is valid.

## URLValidator.__call__#try {lead}
Then check full URL

## URLValidator.__call__#try/except:ValidationError/if:value {lead}
Trivial case failed. Try for possible IDN domain

## URLValidator.__call__#try/except:ValidationError/if:value/try~1/except:ValueError {trail}
for example, "Invalid IPv6 URL"

## URLValidator.__call__#try/except:ValidationError/if:value/try~2/assign:netloc/arg:netloc {trail}
IDN -> ACE

## URLValidator.__call__#try/except:ValidationError/if:value/try~2/except:UnicodeError {trail}
invalid domain part

## URLValidator.__call__#try/else/assign:host_match {lead}
Now verify IPv6 in the netloc part

## URLValidator.__call__#if:len(urlsplit(value).hostname) > 253 {lead}
The maximum length of a full host name is 253 characters per RFC 1034
section 3.1. It's defined to be 255 bytes or less, but this includes
one byte for the length of the name and one byte for the trailing dot
that's used to indicate absolute names in DNS.

## EmailValidator.user_regex#arg:r"(^[-!#$%&'*+/=?^_`{}|~0-9A-Z]+(\.[-!#$%&'*+/=?^_`{}|~0-9A-Z]+)*\Z" r'|^"([\001-\010\013\014\016-\037!#-\[\]-\177]|\\[\001-\011\013\014\016-\177])*"\Z)' {lead}
dot-atom

## EmailValidator.user_regex#arg:r"(^[-!#$%&'*+/=?^_`{}|~0-9A-Z]+(\.[-!#$%&'*+/=?^_`{}|~0-9A-Z]+)*\Z" r'|^"([\001-\010\013\014\016-\037!#-\[\]-\177]|\\[\001-\011\013\014\016-\177])*"\Z)' {trail}
quoted-string

## EmailValidator.domain_regex#arg:r'((?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+)(?:[A-Z0-9-]{2,63}(?<!-))\Z' {lead}
max length for domain name labels is 63 characters per RFC 1034

## EmailValidator.literal_regex#arg:r'\[([A-F0-9:.]+)\]\Z' {lead}
literal form, ipv4 or ipv6 address (SMTP 4.1.3)

## EmailValidator.__call__#if:domain_part not in self.domain_allowlist and not self.validate_domain_part(domain_part)/try {lead}
Try for possible IDN domain-part

## validate_ipv4_address#try/else/if:any( octet != '0' and octet[0] == '0' for octet in value.split('.') ) {lead}
Leading zeros are forbidden to avoid ambiguity with the octal
notation. This restriction is included in Python 3.9.5+.
TODO: Remove when dropping support for PY39.

## ip_address_validators {doc}

    Depending on the given parameters, return the appropriate validators for
    the GenericIPAddressField.
    

## DecimalValidator {doc}

    Validate that the input does not exceed the maximum number of digits
    expected, otherwise raise ValidationError.
    

## DecimalValidator.__call__#if:exponent >= 0/assign:digits {lead}
A positive exponent adds that many trailing zeros.

## DecimalValidator.__call__#if:exponent >= 0/else/if:abs(exponent) > len(digit_tuple) {lead}
If the absolute value of the negative exponent is larger than the
number of digits, then it's the same as the number of digits,
because it'll consume all of the digits in digit_tuple and then
add abs(exponent) - len(digit_tuple) leading zeros after the
decimal point.

## ProhibitNullCharactersValidator {doc}
Validate that the string doesn't contain the null character.
