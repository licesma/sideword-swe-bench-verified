---
style: plain
---

## <module> {doc}
Redis cache backend.

## RedisCacheClient._get_connection_pool_index#if:write or len(self._servers) == 1 {lead}
Write to the first server. Read from other servers if there are more,
otherwise read from the first server.

## RedisCacheClient.get_client#assign:pool {lead}
key is used so that the method signature remains the same and custom
cache client can be implemented which might require the key to select
the server, e.g. sharding.

## RedisCacheClient.set_many#if:timeout is not None/for:key in data {lead}
Setting timeout for each key as redis does not support timeout
with mset().

## RedisCache.get_backend_timeout#return {lead}
The key will be made persistent if None used as a timeout.
Non-positive values will cause the key to be deleted.
