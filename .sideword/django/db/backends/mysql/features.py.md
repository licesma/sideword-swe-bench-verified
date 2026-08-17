---
style: plain
---

## DatabaseFeatures.allow_sliced_subqueries_with_in {lead}
MySQL doesn't support sliced subqueries with IN/ALL/ANY/SOME.

## DatabaseFeatures.supports_partial_indexes {lead}
Neither MySQL nor MariaDB support partial indexes.

## DatabaseFeatures.collate_as_index_expression {lead}
COLLATE must be wrapped in parentheses because MySQL treats COLLATE as an
indexed expression.

## DatabaseFeatures.test_collations#if:self.connection.mysql_is_mariadb and self.connection.mysql_version >= (10, 6)/assign:charset {lead}
utf8 is an alias for utf8mb3 in MariaDB 10.6+.

## DatabaseFeatures._mysql_storage_engine {doc}
Internal method used in Django tests. Don't rely on this from your code

## DatabaseFeatures.allows_auto_pk_0 {doc}

        Autoincrement primary key can be set to 0 if it doesn't generate new
        autoincrement values.
        

## DatabaseFeatures.can_introspect_foreign_keys {doc}
Confirm support for introspected foreign keys

## DatabaseFeatures.supported_explain_formats#assign:formats {lead}
Alias MySQL's TRADITIONAL to TEXT for consistency with other
backends.

## DatabaseFeatures.supports_transactions {doc}

        All storage engines except MyISAM support transactions.
        

## DatabaseFeatures.supports_default_in_lead_lag#return {lead}
To be added in https://jira.mariadb.org/browse/MDEV-12981.
