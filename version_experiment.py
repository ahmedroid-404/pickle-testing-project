import pickle
import hashlib

obj = {
    "name": "Ahmed",
    "age": 23
}

data = pickle.dumps(obj)

hash_value = hashlib.sha256(data).hexdigest()

print(hash_value)
