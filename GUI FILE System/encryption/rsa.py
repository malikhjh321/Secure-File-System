
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import os


def generate_keys():
    # Generate RSA key pair
    key = RSA.generate(2048)

    private_key = key.export_key()
    public_key = key.publickey().export_key()

    return public_key, private_key


def encrypt(data, public_key):
    # Import receiver's public key
    key = RSA.import_key(public_key)

    # Create RSA encryption object
    cipher = PKCS1_OAEP.new(key)

    return cipher.encrypt(data)


def decrypt(encrypted_data, private_key):
    # Import receiver's private key
    key = RSA.import_key(private_key)

    # Create RSA decryption object
    cipher = PKCS1_OAEP.new(key)

    return cipher.decrypt(encrypted_data)


# Testing
if __name__ == "__main__":

    public_key, private_key = generate_keys()

    message = b"Hello Secure Communication"

    encrypted = encrypt(message, public_key)
    decrypted = decrypt(encrypted, private_key)

    print("Original:", message)
    print("Encrypted:", encrypted.hex())
    print("Decrypted:", decrypted)
