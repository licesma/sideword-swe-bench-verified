---
style: plain
---

## Command.handle#if:len(tablenames)/for:tablename in tablenames {lead}
Legacy behavior, tablename specified as argument

## Command.create_table#assign:fields/item:models.CharField(name='cache_key', max_length=255, unique=True, primary_key=True) {lead}
"key" is a reserved word in MySQL, so use "cache_key" instead.
