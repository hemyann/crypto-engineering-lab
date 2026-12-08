"""Training exercise: complete two authenticated-encryption calls."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

NONCE_SIZE = 12
TAG_SIZE = 16

def _cipher(key: bytes) -> AESGCM:
    if len(key) != 32:
        raise ValueError("Expected a 32-byte key")
    return AESGCM(key)

def encrypt_message(key: bytes, message: str) -> bytes:
    cipher = _cipher(key)
    nonce = os.urandom(NONCE_SIZE)
    plaintext = message.encode("utf-8")
    # TODO: call cipher.encrypt with nonce, plaintext and associated data None.
    raise NotImplementedError("Complete encryption")
    return nonce + ciphertext

def decrypt_message(key: bytes, package: bytes) -> str:
    cipher = _cipher(key)
    if len(package) < NONCE_SIZE + TAG_SIZE:
        raise ValueError("Malformed package")
    nonce, ciphertext = package[:NONCE_SIZE], package[NONCE_SIZE:]
    try:
        # TODO: call cipher.decrypt with nonce, ciphertext and associated data None.
        raise NotImplementedError("Complete decryption")
        return plaintext.decode("utf-8")
    except (InvalidTag, UnicodeDecodeError) as exc:
        raise ValueError("Invalid authenticated message") from exc
