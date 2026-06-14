import pickle
import hashlib

def test_protocol_compatibility():

    obj = {
        "name": "Ahmed",
        "age": 23
    }

    for protocol in range(pickle.HIGHEST_PROTOCOL + 1):

        data = pickle.dumps(
            obj,
            protocol=protocol
        )

        recovered = pickle.loads(data)

        assert obj == recovered

def test_protocol_hash_stability():

    obj = [1, 2, 3]

    for protocol in range(
        pickle.HIGHEST_PROTOCOL + 1
    ):

        hashes = []

        for _ in range(20):

            data = pickle.dumps(
                obj,
                protocol=protocol
            )

            hash_value = hashlib.sha256(
                data
            ).hexdigest()

            hashes.append(hash_value)

        assert len(set(hashes)) == 1