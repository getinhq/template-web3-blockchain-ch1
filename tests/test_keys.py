from src.keys import generate_keypair

def test_keypair():
    priv, pub = generate_keypair()
    assert priv and pub and priv != pub
