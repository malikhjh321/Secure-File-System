
import hashlib
import socket
import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from Crypto.Random import get_random_bytes
from encryption.des import encrypt as des_encrypt
from encryption.rsa import encrypt as rsa_encrypt

HOST = "127.0.0.1"
PORT = 5001


def receive_exact(connection, size):
    data = b""

    while len(data) < size:
        chunk = connection.recv(min(4096, size - len(data)))

        if not chunk:
            raise ConnectionError("Connection closed unexpectedly.")

        data += chunk

    return data


def send_file(file_path):
    path = Path(file_path)

    if not path.is_file():
        print("File not found!")
        return

    with open(path, "rb") as file:
        original_data = file.read()

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((HOST, PORT))

            # Receive receiver's public RSA key
            public_key_size = struct.unpack(
                "!I", receive_exact(client, 4)
            )[0]

            if public_key_size > 10000:
                raise ValueError("Invalid public key size.")

            public_key = receive_exact(client, public_key_size)

            # Generate random DES session key
            des_key = get_random_bytes(8)

            # Encrypt DES key using RSA
            encrypted_key = rsa_encrypt(des_key, public_key)

            client.sendall(struct.pack("!I", len(encrypted_key)))
            client.sendall(encrypted_key)

            # Encrypt original file
            encrypted_data = des_encrypt(original_data, des_key)

            # Calculate SHA-256 hash
            file_hash = hashlib.sha256(original_data).hexdigest()

            # Prepare file information
            header = json.dumps({
                "filename": path.name,
                "size": len(encrypted_data),
                "sha256": file_hash
            }).encode("utf-8")

            # Send header and encrypted file
            client.sendall(struct.pack("!I", len(header)))
            client.sendall(header)
            client.sendall(encrypted_data)

        print("RSA key exchange successful!")
        print("File encrypted successfully!")
        print("SHA-256 hash generated!")
        print("Encrypted file sent successfully!")

    except (OSError, ValueError) as error:
        print("Transfer error:", error)


if __name__ == "__main__":
    send_file("test_file.txt")
