---
style: plain
---

## DatabaseFeatures._mysql_storage_engine {doc}
Internal method used in Django tests. Don't rely on this from your code

## DatabaseFeatures.can_introspect_foreign_keys {doc}
Confirm support for introspected foreign keys

## DatabaseFeatures.supports_microsecond_precision#return {lead}
See https://github.com/farcepest/MySQLdb1/issues/24 for the reason
about requiring MySQLdb 1.2.5

## DatabaseFeatures.has_zoneinfo_database#with:self.connection.cursor() {lead}
Test if the time zone definitions are installed.

## DatabaseFeatures.supports_transactions {doc}

        All storage engines except MyISAM support transactions.
        
