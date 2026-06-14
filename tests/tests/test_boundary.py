import pickle
import math


def test_empty_string():

    obj = ""

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_empty_list():

    obj = []

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_empty_dictionary():

    obj = {}

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_large_integer():

    obj = 2 ** 1000

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_long_string():

    obj = "A" * 100000

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_large_list():

    obj = list(range(100000))

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_unicode_string():

    obj = "你好世界"

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_positive_infinity():

    obj = float("inf")

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

def test_negative_infinity():

    obj = float("-inf")

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert obj == recovered

float("nan") == float("nan")

def test_nan():

    obj = float("nan")

    data = pickle.dumps(obj)

    recovered = pickle.loads(data)

    assert math.isnan(recovered)