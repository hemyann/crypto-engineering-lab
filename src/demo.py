from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from src.secure_message import encrypt_message, decrypt_message


def main():
    key = AESGCM.generate_key(bit_length=256)
    original = 'Hello from the Crypto Engineering Lab!'
    package = encrypt_message(key, original)
    print('Encrypted package:', package.hex())
    print('Recovered message:', decrypt_message(key, package))
    tampered = package[:-1] + bytes([package[-1] ^ 1])
    try:
        decrypt_message(key, tampered)
    except ValueError:
        print('Tampered message rejected.')
    else:
        raise RuntimeError('Tampering was not rejected')

if __name__ == '__main__':
    main()
