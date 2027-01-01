
import hashlib


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def verify_integrity(original_hash, received_hash):
    return original_hash == received_hash


# Testing
if __name__ == "__main__":

    file_path = "test_file.txt"

    # Create a sample file
    with open(file_path, "w") as file:
        file.write("Hello Secure File Communication")

    original_hash = calculate_hash(file_path)

    received_hash = calculate_hash(file_path)

    print("Original SHA-256:", original_hash)
    print("Received SHA-256:", received_hash)

    if verify_integrity(original_hash, received_hash):
        print("Integrity Verified: File is unchanged.")
    else:
        print("Integrity Failed: File has changed.")
