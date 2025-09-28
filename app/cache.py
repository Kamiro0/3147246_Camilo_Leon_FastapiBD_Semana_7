import time

# Diccionario global para cache
_cache_store = {}

def get_cache(key: str):
    entry = _cache_store.get(key)
    if entry:
        value, expires_at = entry
        if time.time() < expires_at:
            return value
        else:
            # Expirado, se borra
            del _cache_store[key]
    return None

def set_cache(key: str, value, ttl: int = 60):
    expires_at = time.time() + ttl
    _cache_store[key] = (value, expires_at)
