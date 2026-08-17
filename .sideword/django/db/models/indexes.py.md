---
style: plain
---

## MAX_NAME_LENGTH {lead}
The max length of the names of the indexes (restricted to 30 due to Oracle)

## Index.fields_orders {lead}
A list of 2-tuple with the field name and ordering ('' or 'DESC').

## Index.check_name#if:self.name[0] == '_' {lead}
Name can't start with an underscore on Oracle; prepend D if needed.

## Index.check_name#if:self.name[0] == '_'/elif:self.name[0].isdigit() {lead}
Name can't start with a number on Oracle; prepend D if needed.

## Index._hash_generator {doc}

        Generate a 32-bit digest of a set of arguments that can be used to
        shorten identifying names.
        

## Index.set_name_with_model {doc}

        Generate a unique name for the index.

        The name is divided into 3 parts - table name (12 chars), field name
        (8 chars) and unique hash + suffix (10 chars). Each part is made to
        fit its size by truncating the excess length.
        
