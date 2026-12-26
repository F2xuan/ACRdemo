import pickle


def load_session(cookie_hex):
    return pickle.loads(bytes.fromhex(cookie_hex))
