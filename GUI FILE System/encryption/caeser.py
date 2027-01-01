
def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


# Testing
if __name__ == "__main__":
    message = "HELLO WORLD"
    key = 3

    encrypted = encrypt(message, key)
    decrypted = decrypt(encrypted, key)

    print("Original:", message)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
