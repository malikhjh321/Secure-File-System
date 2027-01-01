
import hashlib
import socket
import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from encryption.des import decrypt as des_decrypt
from encryption.rsa import generate_keys, decrypt as rsa_decrypt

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


def start_receiver():

    public_key, private_key = generate_keys()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)

        print("Receiver waiting for sender...")

        connection, address = server.accept()

        with connection:
            print("Connected to:", address)

            # Send public RSA key
            connection.sendall(struct.pack("!I", len(public_key)))
            connection.sendall(public_key)

            # Receive encrypted DES key
            key_size = struct.unpack(
                "!I", receive_exact(connection, 4)
            )[0]

            if key_size != 256:
                raise ValueError("Invalid RSA key data.")

            encrypted_key = receive_exact(connection, key_size)

            # Recover DES key
            des_key = rsa_decrypt(encrypted_key, private_key)

            print("RSA session key recovered!")

            # Receive file information
            header_size = struct.unpack(
                "!I", receive_exact(connection, 4)
            )[0]

            if header_size > 65536:
                raise ValueError("Invalid header size.")

            header = json.loads(
                receive_exact(connection, header_size).decode("utf-8")
            )

            filename = Path(header["filename"]).name
            file_size = header["size"]

            if not isinstance(file_size, int) or file_size < 16:
                raise ValueError("Invalid encrypted file size.")

            encrypted_data = receive_exact(connection, file_size)

            # Decrypt file
            original_data = des_decrypt(encrypted_data, des_key)

            print("Encrypted file received!")
            print("File decrypted successfully!")

            # SHA-256 verification
            received_hash = hashlib.sha256(original_data).hexdigest()
            original_hash = header["sha256"]

            if received_hash != original_hash:
                print("Integrity verification failed!")
                return

            print("SHA-256 integrity verified!")

            # Save verified file
            output_path = Path("received_" + filename)

            with open(output_path, "wb") as file:
                file.write(original_data)

            print("Saved as:", output_path)


if __name__ == "__main__":
    start_receiver()
