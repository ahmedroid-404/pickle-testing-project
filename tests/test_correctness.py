import pickle


# -------------------------
# Primitive Types
# -------------------------

def test_integer_correctness():
    obj = 42

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_float_correctness():
    obj = 3.14159

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_string_correctness():
    obj = "Hello World"

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_boolean_correctness():
    obj = True

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_none_correctness():
    obj = None

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


# -------------------------
# Collections
# -------------------------

def test_list_correctness():
    obj = [1, 2, 3, 4]

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_tuple_correctness():
    obj = (1, 2, 3)

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_dictionary_correctness():
    obj = {
        "name": "Ahmed",
        "age": 23
    }

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


def test_set_correctness():
    obj = {1, 2, 3}

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered


# -------------------------
# Nested Structure
# -------------------------

def test_nested_structure_correctness():
    obj = {
        "students": [
            {
                "name": "Ahmed",
                "courses": ["SQA", "AI"]
            }
        ]
    }

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

class Student:
    def __init__(self, name):
        self.name = name


def test_custom_class_correctness():

    obj = Student("Ahmed")

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj.name == recovered.name

def test_recursive_structure_correctness():

    obj = []

    obj.append(obj)

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert recovered[0] is recovered