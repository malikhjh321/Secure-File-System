
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256


def generate_keys():
    key = RSA.generate(2048)

    private_key = key
    public_key = key.publickey()

    return private_key, public_key


def sign_file(file_path, private_key):
    sha256 = SHA256.new()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    signature = pkcs1_15.new(private_key).sign(sha256)

    return signature


def verify_signature(file_path, signature, public_key):
    sha256 = SHA256.new()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    try:
        pkcs1_15.new(public_key).verify(sha256, signature)
        return True
    except (ValueError, TypeError):
        return False


if __name__ == "__main__":
    private_key, public_key = generate_keys()

    with open("test_file.txt", "w") as file:
        file.write("Secure File Communication Project")

    signature = sign_file("test_file.txt", private_key)

    result = verify_signature("test_file.txt", signature, public_key)

    if result:
        print("Digital Signature: Verified")
    else:
        print("Digital Signature: Failed")
        
with open("test_file.txt", "a") as file:
    file.write(" Modified")