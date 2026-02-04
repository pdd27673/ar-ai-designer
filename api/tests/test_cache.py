import time
from api.app.utils.cache import TTLCache


def test_cache_set_and_get():
    cache = TTLCache(ttl_seconds=10)
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"


def test_cache_miss():
    cache = TTLCache(ttl_seconds=10)
    assert cache.get("nonexistent") is None


def test_cache_expiration():
    cache = TTLCache(ttl_seconds=1)
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"
    
    time.sleep(1.1)
    assert cache.get("key1") is None
