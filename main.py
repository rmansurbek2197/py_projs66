class TTLCache:
    def __init__(self, ttl=60):
        self.cache = {}
        self.ttl = ttl

    def get(self, key):
        if key in self.cache:
            value, expiry = self.cache[key]
            if expiry > time.time():
                return value
            else:
                del self.cache[key]
        return None

    def set(self, key, value):
        expiry = time.time() + self.ttl
        self.cache[key] = (value, expiry)

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]

    def clear(self):
        self.cache.clear()

import time
import threading

class TTLCacheManager:
    def __init__(self, ttl=60):
        self.cache = TTLCache(ttl)
        self.lock = threading.Lock()

    def get(self, key):
        with self.lock:
            return self.cache.get(key)

    def set(self, key, value):
        with self.lock:
            self.cache.set(key, value)

    def delete(self, key):
        with self.lock:
            self.cache.delete(key)

    def clear(self):
        with self.lock:
            self.cache.clear()

def worker(cache_manager, key, value):
    cache_manager.set(key, value)
    print(cache_manager.get(key))

cache_manager = TTLCacheManager(ttl=30)
thread1 = threading.Thread(target=worker, args=(cache_manager, 'key1', 'value1'))
thread2 = threading.Thread(target=worker, args=(cache_manager, 'key2', 'value2'))
thread1.start()
thread2.start()
thread1.join()
thread2.join()
print(cache_manager.get('key1'))
print(cache_manager.get('key2'))
time.sleep(31)
print(cache_manager.get('key1'))
print(cache_manager.get('key2'))