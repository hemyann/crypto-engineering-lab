import pytest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from src.secure_message import encrypt_message, decrypt_message

@pytest.fixture
def key():
    return AESGCM.generate_key(bit_length=256)

@pytest.mark.parametrize('message', ['Hello', '', 'مرحبا'])
def test_round_trip(key, message):
    assert decrypt_message(key, encrypt_message(key, message)) == message

def test_fresh_nonce(key):
    assert encrypt_message(key, 'same')[:12] != encrypt_message(key, 'same')[:12]

def test_wrong_key(key):
    with pytest.raises(ValueError):
        decrypt_message(AESGCM.generate_key(bit_length=256), encrypt_message(key, 'hello'))

def test_tampered(key):
    p = encrypt_message(key, 'hello')
    with pytest.raises(ValueError):
        decrypt_message(key, p[:-1] + bytes([p[-1] ^ 1]))

def test_truncated(key):
    with pytest.raises(ValueError):
        decrypt_message(key, b'abc')

def test_invalid_key():
    with pytest.raises(ValueError):
        encrypt_message(b'bad', 'hello')
