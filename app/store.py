import time


class KeyValueStore:
    def __init__(self):
        self.store = {}
        self.expiry = {}

    def set(self, key, value, ttl=None):
        self.store[key] = value

        if ttl:
            self.expiry[key] = time.time() + ttl

    def get(self, key):
        if key in self.expiry:
            if time.time() > self.expiry[key]:
                del self.store[key]
                del self.expiry[key]
                return None

        return self.store.get(key)

    def delete(self, key):
        if key in self.store:
            del self.store[key]

        if key in self.expiry:
            del self.expiry[key]

        return "OK"
