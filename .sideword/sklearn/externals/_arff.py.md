---
style: sphinx
---

## <module> {lead}
=============================================================================
Federal University of Rio Grande do Sul (UFRGS)
Connectionist Artificial Intelligence Laboratory (LIAC)
Renato de Pontes Pereira - rppereira@inf.ufrgs.br
=============================================================================
Copyright (c) 2011 Renato de Pontes Pereira, renato.ppontes at gmail dot com

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
=============================================================================

## <module> {doc}

The liac-arff module implements functions to read and write ARFF files in
Python. It was created in the Connectionist Artificial Intelligence Laboratory
(LIAC), which takes place at the Federal University of Rio Grande do Sul
(UFRGS), in Brazil.

ARFF (Attribute-Relation File Format) is an file format specially created for
describe datasets which are commonly used for machine learning experiments and
softwares. This file format was created to be used in Weka, the best
representative software for machine learning automated experiments.

An ARFF file can be divided into two sections: header and data. The Header
describes the metadata of the dataset, including a general description of the
dataset, its name and its attributes. The source below is an example of a
header section in a XOR dataset::

    %
    % XOR Dataset
    %
    % Created by Renato Pereira
    %            rppereira@inf.ufrgs.br
    %            http://inf.ufrgs.br/~rppereira
    %
    %
    @RELATION XOR

    @ATTRIBUTE input1 REAL
    @ATTRIBUTE input2 REAL
    @ATTRIBUTE y REAL

The Data section of an ARFF file describes the observations of the dataset, in
the case of XOR dataset::

    @DATA
    0.0,0.0,0.0
    0.0,1.0,1.0
    1.0,0.0,1.0
    1.0,1.0,0.0
    %
    %
    %

Notice that several lines are starting with an ``%`` symbol, denoting a
comment, thus, lines with ``%`` at the beginning will be ignored, except by the
description part at the beginning of the file. The declarations ``@RELATION``,
``@ATTRIBUTE``, and ``@DATA`` are all case insensitive and obligatory.

For more information and details about the ARFF file description, consult
http://www.cs.waikato.ac.nz/~ml/weka/arff.html


ARFF Files in Python
~~~~~~~~~~~~~~~~~~~~

This module uses built-ins python objects to represent a deserialized ARFF
file. A dictionary is used as the container of the data and metadata of ARFF,
and have the following keys:

- **description**: (OPTIONAL) a string with the description of the dataset.
- **relation**: (OBLIGATORY) a string with the name of the dataset.
- **attributes**: (OBLIGATORY) a list of attributes with the following
  template::

    (attribute_name, attribute_type)

  the attribute_name is a string, and attribute_type must be an string
  or a list of strings.
- **data**: (OBLIGATORY) a list of data instances. Each data instance must be
  a list with values, depending on the attributes.

The above keys must follow the case which were described, i.e., the keys are
case sensitive. The attribute type ``attribute_type`` must be one of these
strings (they are not case sensitive): ``NUMERIC``, ``INTEGER``, ``REAL`` or
``STRING``. For nominal attributes, the ``atribute_type`` must be a list of
strings.

In this format, the XOR dataset presented above can be represented as a python
object as::

    xor_dataset = {
        'description': 'XOR Dataset',
        'relation': 'XOR',
        'attributes': [
            ('input1', 'REAL'),
            ('input2', 'REAL'),
            ('y', 'REAL'),
        ],
        'data': [
            [0.0, 0.0, 0.0],
            [0.0, 1.0, 1.0],
            [1.0, 0.0, 1.0],
            [1.0, 1.0, 0.0]
        ]
    }


Features
~~~~~~~~

This module provides several features, including:

- Read and write ARFF files using python built-in structures, such dictionaries
  and lists;
- Supports `scipy.sparse.coo <http://docs.scipy
  .org/doc/scipy/reference/generated/scipy.sparse.coo_matrix.html#scipy.sparse.coo_matrix>`_
  and lists of dictionaries as used by SVMLight
- Supports the following attribute types: NUMERIC, REAL, INTEGER, STRING, and
  NOMINAL;
- Has an interface similar to other built-in modules such as ``json``, or
  ``zipfile``;
- Supports read and write the descriptions of files;
- Supports missing values and names with spaces;
- Supports unicode values and names;
- Fully compatible with Python 2.7+, Python 3.3+, pypy and pypy3;
- Under `MIT License <http://opensource.org/licenses/MIT>`_



## _SIMPLE_TYPES {lead}
CONSTANTS ===================================================================

## _build_re_values#assign:value_re {lead}
a value is surrounded by " or by ' or contains no quotables

## _build_re_values#assign:dense {lead}
This captures (value, error) groups. Because empty values are allowed,
we cannot just look for empty values to handle syntax errors.
We presume the line has had ',' prepended...

## _build_re_values#assign:sparse {lead}
This captures (key, value) groups and will have an empty key/value
in case of syntax errors.
It does not ensure that the line starts with '{' or ends with '}'.

## _parse_values {doc}
(INTERNAL) Split a line into a list of values

## _parse_values#if:not _RE_NONTRIVIAL_DATA.search(s)/return {lead}
Fast path for trivial cases (unfortunately we have to handle missing
values because of the empty string case :(.)

## _parse_values#assign:values, errors {lead}
_RE_DENSE_VALUES tokenizes despite quoting, whitespace, etc.

## _parse_values#if:_RE_SPARSE_LINE.match(s)/try/except:ValueError/for:match in _RE_SPARSE_KEY_VALUES.finditer(s) {lead}
an ARFF syntax error in sparse data

## _parse_values#if:_RE_SPARSE_LINE.match(s)/else/for:match in _RE_DENSE_VALUES.finditer(s) {lead}
an ARFF syntax error

## DENSE {trail}
Constant value representing a dense matrix

## COO {trail}
Constant value representing a sparse matrix in coordinate format

## LOD {trail}
Constant value representing a sparse matrix in list of

## LOD {post}
dictionaries format

## DENSE_GEN {trail}
Generator of dictionaries

## LOD_GEN {trail}
Generator of dictionaries

## PY3 {lead~1}
=============================================================================

## PY3 {lead~2}
COMPATIBILITY WITH PYTHON 3 =================================================

## PY2 {lead}
COMPABILITY WITH PYTHON 2 ===================================================
=============================================================================

## ArffException {lead}
EXCEPTIONS ==================================================================

## BadRelationFormat {doc}
Error raised when the relation declaration is in an invalid format.

## BadAttributeFormat {doc}
Error raised when some attribute declaration is in an invalid format.

## BadDataFormat {doc}
Error raised when some data instance is in an invalid format.

## BadAttributeType {doc}
Error raised when some invalid type is provided into the attribute
    declaration.

## BadAttributeName {doc}
Error raised when an attribute name is provided twice the attribute
    declaration.

## BadNominalValue {doc}
Error raised when a value in used in some data instance but is not
    declared into it respective attribute declaration.

## BadNominalFormatting {doc}
Error raised when a nominal value with space is not properly quoted.

## BadNumericalValue {doc}
Error raised when and invalid numerical value is used in some data
    instance.

## BadStringValue {doc}
Error raise when a string contains space but is not quoted.

## BadLayout {doc}
Error raised when the layout of the ARFF file has something wrong.

## BadObject {doc}
Error raised when the object representing the ARFF file has something
    wrong.

## _unescape_sub_callback {lead~1}
=============================================================================

## _unescape_sub_callback {lead~2}
INTERNAL ====================================================================

## NominalConversor.__call__#if:value not in self.values/if:value == 0/return {lead}
Sparse decode
See issue #52: nominals should take their first value when
unspecified in a sparse matrix. Naturally, this is consistent
with EncodedNominalConversor.

## DenseGeneratorData {doc}
Internal helper class to allow for different matrix types without
    making the code a huge collection of if statements.

## DenseGeneratorData.decode_rows#for:row in stream/if:isinstance(values, dict)/assign:values {lead}
XXX: int 0 is used for implicit values, not '0'

## DenseGeneratorData.encode_data {doc}
(INTERNAL) Encodes a line of data.

        Data instances follow the csv format, i.e, attribute values are
        delimited by commas. After converted from csv.

        :param data: a list of values.
        :param attributes: a list of attributes. Used to check if data is valid.
        :return: a string with the encoded data line.
        

## _DataListMixin {doc}
Mixin to return a list from decode_rows instead of a generator

## COOData.decode_rows#for:i, row in enumerate(stream)/try/except:IndexError/raise:BadDataFormat {lead}
conversor out of range

## COOData.encode_data#if:not all(row[i] <= row[i + 1] for i in xrange(len(row) - 1)) {lead}
Check if the rows are sorted

## COOData.encode_data#for:v, col, row in zip(data, col, row)/if:row > current_row/while:current_row < row {lead}
Add empty rows if necessary

## LODGeneratorData.decode_rows#for:row in stream/try/except:IndexError/raise:BadDataFormat {lead}
conversor out of range

## _get_data_object_for_encoding#if:hasattr(matrix, 'format') {lead}
Probably a scipy.sparse

## ArffDecoder {lead~1}
=============================================================================

## ArffDecoder {lead~2}
ADVANCED INTERFACE ==========================================================

## ArffDecoder {doc}
An ARFF decoder.

## ArffDecoder.__init__ {doc}
Constructor.

## ArffDecoder._decode_comment {doc}
(INTERNAL) Decodes a comment line.

        Comments are single line strings starting, obligatorily, with the ``%``
        character, and can have any symbol, including whitespaces or special
        characters.

        This method must receive a normalized string, i.e., a string without
        padding, including the "\r\n" characters.

        :param s: a normalized string.
        :return: a string with the decoded comment.
        

## ArffDecoder._decode_relation {doc}
(INTERNAL) Decodes a relation line.

        The relation declaration is a line with the format ``@RELATION
        <relation-name>``, where ``relation-name`` is a string. The string must
        start with alphabetic character and must be quoted if the name includes
        spaces, otherwise this method will raise a `BadRelationFormat` exception.

        This method must receive a normalized string, i.e., a string without
        padding, including the "\r\n" characters.

        :param s: a normalized string.
        :return: a string with the decoded relation name.
        

## ArffDecoder._decode_attribute {doc}
(INTERNAL) Decodes an attribute line.

        The attribute is the most complex declaration in an arff file. All
        attributes must follow the template::

             @attribute <attribute-name> <datatype>

        where ``attribute-name`` is a string, quoted if the name contains any
        whitespace, and ``datatype`` can be:

        - Numerical attributes as ``NUMERIC``, ``INTEGER`` or ``REAL``.
        - Strings as ``STRING``.
        - Dates (NOT IMPLEMENTED).
        - Nominal attributes with format:

            {<nominal-name1>, <nominal-name2>, <nominal-name3>, ...}

        The nominal names follow the rules for the attribute names, i.e., they
        must be quoted if the name contains whitespaces.

        This method must receive a normalized string, i.e., a string without
        padding, including the "\r\n" characters.

        :param s: a normalized string.
        :return: a tuple (ATTRIBUTE_NAME, TYPE_OR_VALUES).
        

## ArffDecoder._decode_attribute#assign:m {lead}
Verify the general structure of declaration

## ArffDecoder._decode_attribute#assign:name, type_ {lead}
Extracts the raw name and type

## ArffDecoder._decode_attribute#assign:name {lead}
Extracts the final name

## ArffDecoder._decode_attribute#if:_RE_TYPE_NOMINAL.match(type_) {lead}
Extracts the final type

## ArffDecoder._decode_attribute#if:_RE_TYPE_NOMINAL.match(type_)/else/assign:type_ {lead}
If not nominal, verify the type name

## ArffDecoder._decode {doc}
Do the job the ``encode``.

## ArffDecoder._decode#assign:self._current_line {lead}
Make sure this method is idempotent

## ArffDecoder._decode#if:isinstance(s, basestring) {lead}
If string, convert to a list of lines

## ArffDecoder._decode#assign:obj {lead}
Create the return object

## ArffDecoder._decode#assign:data {lead}
Create the data helper object

## ArffDecoder._decode#assign:STATE {lead}
Read all lines

## ArffDecoder._decode#for:row in s/assign:row {lead}
Ignore empty lines

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION {lead}
DESCRIPTION -----------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/assign:obj['description'] {post}
-----------------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_RELATION) {lead}
RELATION --------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_RELATION) {post}
-----------------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_ATTRIBUTE) {lead}
ATTRIBUTE -------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_ATTRIBUTE) {post}
-----------------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_DATA) {lead}
DATA ------------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_DATA) {post}
-----------------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_COMMENT) {lead}
COMMENT ---------------------------------------------------------

## ArffDecoder._decode#for:row in s/if:u_row.startswith(_TK_DESCRIPTION) and STATE == _TK_DESCRIPTION/elif:u_row.startswith(_TK_COMMENT) {post}
-----------------------------------------------------------------

## ArffDecoder._decode#for:row in s/else/raise:BadLayout {lead}
Never found @DATA

## ArffDecoder._decode.stream#for:row in s/if:row and not row.startswith(_TK_COMMENT) {lead}
Ignore empty lines and comment lines.

## ArffDecoder._decode#assign:obj['data'] {lead}
Alter the data object

## ArffDecoder.decode {doc}
Returns the Python representation of a given ARFF file.

        When a file object is passed as an argument, this method reads lines
        iteratively, avoiding to load unnecessary information to the memory.

        :param s: a string or file object with the ARFF file.
        :param encode_nominal: boolean, if True perform a label encoding
            while reading the .arff file.
        :param return_type: determines the data structure used to store the
            dataset. Can be one of `arff.DENSE`, `arff.COO`, `arff.LOD`,
            `arff.DENSE_GEN` or `arff.LOD_GEN`.
            Consult the sections on `working with sparse data`_ and `loading
            progressively`_.
        

## ArffEncoder {doc}
An ARFF encoder.

## ArffEncoder._encode_comment {doc}
(INTERNAL) Encodes a comment line.

        Comments are single line strings starting, obligatorily, with the ``%``
        character, and can have any symbol, including whitespaces or special
        characters.

        If ``s`` is None, this method will simply return an empty comment.

        :param s: (OPTIONAL) string.
        :return: a string with the encoded comment line.
        

## ArffEncoder._encode_relation {doc}
(INTERNAL) Decodes a relation line.

        The relation declaration is a line with the format ``@RELATION
        <relation-name>``, where ``relation-name`` is a string.

        :param name: a string.
        :return: a string with the encoded relation declaration.
        

## ArffEncoder._encode_attribute {doc}
(INTERNAL) Encodes an attribute line.

        The attribute follow the template::

             @attribute <attribute-name> <datatype>

        where ``attribute-name`` is a string, and ``datatype`` can be:

        - Numerical attributes as ``NUMERIC``, ``INTEGER`` or ``REAL``.
        - Strings as ``STRING``.
        - Dates (NOT IMPLEMENTED).
        - Nominal attributes with format:

            {<nominal-name1>, <nominal-name2>, <nominal-name3>, ...}

        This method must receive a the name of the attribute and its type, if
        the attribute type is nominal, ``type`` must be a list of values.

        :param name: a string.
        :param type_: a string or a list of string.
        :return: a string with the encoded attribute declaration.
        

## ArffEncoder.encode {doc}
Encodes a given object to an ARFF file.

        :param obj: the object containing the ARFF information.
        :return: the ARFF file as an unicode string.
        

## ArffEncoder.iter_encode {doc}
The iterative version of `arff.ArffEncoder.encode`.

        This encodes iteratively a given object and return, one-by-one, the
        lines of the ARFF file.

        :param obj: the object containing the ARFF information.
        :return: (yields) the ARFF file as unicode strings.
        

## ArffEncoder.iter_encode#if:obj.get('description', None) {lead}
DESCRIPTION

## ArffEncoder.iter_encode#if:not obj.get('relation') {lead}
RELATION

## ArffEncoder.iter_encode#if:not obj.get('attributes') {lead}
ATTRIBUTES

## ArffEncoder.iter_encode#for:attr in obj['attributes']/if:not isinstance(attr, (tuple, list)) or len(attr) != 2 or not isinstance(attr[0], basestring) {lead}
Verify for bad object format

## ArffEncoder.iter_encode#for:attr in obj['attributes']/if:isinstance(attr[1], basestring)/if:attr[1] not in _SIMPLE_TYPES {lead}
Verify for invalid types

## ArffEncoder.iter_encode#for:attr in obj['attributes']/if:isinstance(attr[1], basestring)/elif:not isinstance(attr[1], (tuple, list)) {lead}
Verify for bad object format

## ArffEncoder.iter_encode#for:attr in obj['attributes']/if:attr[0] in attribute_names {lead}
Verify attribute name is not used twice

## ArffEncoder.iter_encode#yield~4 {lead}
DATA

## load {lead~1}
=============================================================================

## load {lead~2}
BASIC INTERFACE =============================================================

## load {doc}
Load a file-like object containing the ARFF document and convert it into
    a Python object.

    :param fp: a file-like object.
    :param encode_nominal: boolean, if True perform a label encoding
        while reading the .arff file.
    :param return_type: determines the data structure used to store the
        dataset. Can be one of `arff.DENSE`, `arff.COO`, `arff.LOD`,
        `arff.DENSE_GEN` or `arff.LOD_GEN`.
        Consult the sections on `working with sparse data`_ and `loading
        progressively`_.
    :return: a dictionary.
     

## loads {doc}
Convert a string instance containing the ARFF document into a Python
    object.

    :param s: a string object.
    :param encode_nominal: boolean, if True perform a label encoding
        while reading the .arff file.
    :param return_type: determines the data structure used to store the
        dataset. Can be one of `arff.DENSE`, `arff.COO`, `arff.LOD`,
        `arff.DENSE_GEN` or `arff.LOD_GEN`.
        Consult the sections on `working with sparse data`_ and `loading
        progressively`_.
    :return: a dictionary.
    

## dump {doc}
Serialize an object representing the ARFF document to a given file-like
    object.

    :param obj: a dictionary.
    :param fp: a file-like object.
    

## dumps {doc}
Serialize an object representing the ARFF document, returning a string.

    :param obj: a dictionary.
    :return: a string with the ARFF document.
    

## dumps {post}
=============================================================================
