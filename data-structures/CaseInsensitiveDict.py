from collections.abc import MutableMapping

_MISSING = object()

class CaseInsensitiveDict(MutableMapping):
    def __init__(self, data=None, **kwargs):
        self._store = {}          # lowercased key -> (original_key, value)
        self.update(data or {}, **kwargs)

    def __setitem__(self, key, value):
        self._store[key.lower()] = (key, value)

    def __getitem__(self, key):
        return self._store[key.lower()][1]

    def __delitem__(self, key):
        del self._store[key.lower()]

    def __iter__(self):
        return (k for k, _ in self._store.values())

    def __len__(self):
        return len(self._store)

    def pop(self, key, default=_MISSING):
        try:
            _, value = self._store.pop(key)
        except KeyError:
            if default is _MISSING:
                raise
            return default
        return value

# diff
# -    def pop(self, key, default=_MISSING):
# -        try:
# -            _, value = self._store.pop(key)
# -        except KeyError:
# -            if default is _MISSING:
# -                raise
# -            return default
# -        return value

# +    def pop(self, key, default=None):
# +        # Single lookup; default is wrapped so [1] works on both paths
# +        return self._store.pop(key.lower(), (None, default))[1]
    
def test_pop_with_default():
    h = CaseInsensitiveDict()
    assert h.pop("X-Missing", "fallback") == "fallback"

def test_pop_missing_key_raises():
    h = CaseInsensitiveDict()
    with pytest.raises(KeyError):
        h.pop("X-Missing")

def test_contains_is_case_insensitive():
    h = CaseInsensitiveDict({"Accept": "*/*"})
    assert "accept" in h