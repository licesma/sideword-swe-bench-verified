---
style: plain
---

## uninstall_if_needed {doc}

    Undo the effects of PostgresConfig.ready() when django.contrib.postgres
    is "uninstalled" by override_settings().
    

## uninstall_if_needed#if:not enter and setting == 'INSTALLED_APPS' and 'django.contrib.postgres' not in set(value)/call:setting_changed.disconnect {lead}
Disconnect this receiver until the next time this app is installed
and ready() connects it again to prevent unnecessary processing on
each setting change.

## PostgresConfig.ready#for:conn in connections.all() {lead}
Connections may already exist before we are called.
