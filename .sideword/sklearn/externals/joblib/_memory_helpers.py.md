---
style: plain
---

## <module>#try/import:tokenize {lead}
Available in Python 3

## <module>#try/except:ImportError/import:codecs {lead}
Copied from python3 tokenize

## _get_normal_name {doc}
Imitates get_normal_name in tokenizer.c.

## _get_normal_name#assign:enc {lead}
Only care about the first 12 characters.

## _detect_encoding {doc}

        The detect_encoding() function is used to detect the encoding that
        should be used to decode a Python source file.  It requires one
        argment, readline, in the same way as the tokenize() generator.

        It will call readline a maximum of twice, and return the encoding used
        (as a string) and a list of any lines (left as bytes) it has read in.

        It detects the encoding from the presence of a utf-8 bom or an encoding
        cookie as specified in pep-0263.  If both a bom and a cookie are
        present, but disagree, a SyntaxError will be raised.  If the encoding
        cookie is an invalid charset, raise a SyntaxError.  Note that if a
        utf-8 bom is found, 'utf-8-sig' is returned.

        If no encoding is specified, then the default of 'utf-8' will be
        returned.
        

## _detect_encoding.find_cookie#try~2/except:LookupError/raise:SyntaxError {lead}
This behaviour mimics the Python interpreter

## _detect_encoding.find_cookie#if:bom_found/if:codec.name != 'utf-8'/raise:SyntaxError {lead}
This behaviour mimics the Python interpreter

## open_py_source {doc}
Open a file in read only mode using the encoding detected by
        detect_encoding().
        
