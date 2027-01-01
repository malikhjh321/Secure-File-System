
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes


def encrypt(data, key):
    if len(key) != 8:
        raise ValueError("DES key must be exactly 8 bytes.")

    # Generate a random initialization vector
    iv = get_random_bytes(8)

    # Create DES cipher
    cipher = DES.new(key, DES.MODE_CBC, iv)

    # Encrypt the data
    encrypted_data = cipher.encrypt(pad(data, DES.block_size))

    # Store IV with encrypted data
    return iv + encrypted_data


def decrypt(encrypted_data, key):
    if len(key) != 8:
        raise ValueError("DES key must be exactly 8 bytes.")

    if len(encrypted_data) < 16 or len(encrypted_data) % 8 != 0:
        raise ValueError("Invalid encrypted data.")

    # Extract initialization vector
    iv = encrypted_data[:8]
    ciphertext = encrypted_data[8:]

    # Create DES cipher
    cipher = DES.new(key, DES.MODE_CBC, iv)

    # Decrypt and remove padding
    decrypted_data = unpad(
        cipher.decrypt(ciphertext),
        DES.block_size
    )

    return decrypted_data


# Testing
if __name__ == "__main__":

    message = b"Hello Secure Communication"

    # DES requires an 8-byte key
    key = b"12345678"

    encrypted = encrypt(message, key)
    decrypted = decrypt(encrypted, key)

    print("Original:", message)
    print("Encrypted:", encrypted.hex())
    print("Decrypted:", decrypted)
