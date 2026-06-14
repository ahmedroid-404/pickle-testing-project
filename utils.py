import pickle
import hashlib


def serialize_object(obj, protocol=pickle.HIGHEST_PROTOCOL):
    return pickle.dumps(obj, protocol=protocol)


def deserialize_object(data):
    return pickle.loads(data)


def generate_sha256(data):
    return hashlib.sha256(data).hexdigest()