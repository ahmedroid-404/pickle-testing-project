import pickle

from hypothesis import given
from hypothesis import strategies as st
from hypothesis import settings

settings.register_profile(
    "ci",
    max_examples=100
)

settings.load_profile("ci")


@given(st.integers())
def test_random_integer_correctness(value):

    data = pickle.dumps(value)

    recovered = pickle.loads(data)

    assert value == recovered

@given(st.text())
def test_random_string_correctness(value):

    data = pickle.dumps(value)

    recovered = pickle.loads(data)

    assert value == recovered

@given(st.lists(st.integers()))
def test_random_list_correctness(value):

    data = pickle.dumps(value)

    recovered = pickle.loads(data)

    assert value == recovered

@given(
    st.dictionaries(
        keys=st.text(),
        values=st.integers()
    )
)
def test_random_dictionary_correctness(value):

    data = pickle.dumps(value)

    recovered = pickle.loads(data)

    assert value == recovered