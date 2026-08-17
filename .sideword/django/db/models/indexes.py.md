---
style: plain
---

## Index.max_name_length {lead}
The max length of the name of the index (restricted to 30 for
cross-database compatibility with Oracle)

## Index.fields_orders {lead}
A list of 2-tuple with the field name and ordering ('' or 'DESC').

## Index.clone {doc}
Create a copy of this Index.

## Index.set_name_with_model {doc}

        Generate a unique name for the index.

        The name is divided into 3 parts - table name (12 chars), field name
        (8 chars) and unique hash + suffix (10 chars). Each part is made to
        fit its size by truncating the excess length.
        

## Index.set_name_with_model#assign:hash_data {lead}
The length of the parts of the name is based on the default max
length of 30 characters.

## IndexExpression {doc}
Order and wrap expressions for CREATE INDEX statements.

## IndexExpression.set_wrapper_classes#if:connection and connection.features.collate_as_index_expression {lead}
Some databases (e.g. MySQL) treats COLLATE as an indexed expression.

## IndexExpression.resolve_expression#assign:index_expressions, wrappers {lead}
Split expressions and wrappers.

## IndexExpression.resolve_expression#assign:root_expression {lead}
Wrap expressions in parentheses if they are not column references.

## IndexExpression.resolve_expression#if:wrappers/assign:wrappers~1 {lead}
Order wrappers and set their expressions.

## IndexExpression.resolve_expression#if:wrappers/call:wrappers[-1].set_source_expressions {lead}
Set the root expression on the deepest wrapper.

## IndexExpression.resolve_expression#if:wrappers/else/call:self.set_source_expressions {lead}
Use the root expression, if there are no wrappers.

## IndexExpression.as_sqlite#return {lead}
Casting to numeric is unnecessary.
