import pickle
import hashlib


def generate_hash(data):
    return hashlib.sha256(data).hexdigest()


def test_integer_stability():

    obj = 42

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1

def test_string_stability():

    obj = "Hello World"

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1

def test_list_stability():

    obj = [1, 2, 3, 4]

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1

def test_dictionary_stability():

    obj = {
        "name": "Ahmed",
        "age": 23
    }

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1

def test_nested_structure_stability():

    obj = {
        "students": [
            {
                "name": "Ahmed"
            }
        ]
    }

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1

class Student:

    def __init__(self, name):
        self.name = name

def test_custom_class_stability():

    obj = Student("Ahmed")

    hashes = []

    for _ in range(100):

        serialized = pickle.dumps(obj)

        hashes.append(
            generate_hash(serialized)
        )

    assert len(set(hashes)) == 1