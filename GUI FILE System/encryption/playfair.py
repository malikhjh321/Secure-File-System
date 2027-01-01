
def create_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    characters = ""

    for char in key + alphabet:
        if char.isalpha() and char not in characters:
            characters += char

    return [list(characters[i:i+5]) for i in range(0, 25, 5)]


def prepare_text(text):
    text = ''.join(
        char for char in text.upper()
        if char.isalpha()
    ).replace("J", "I")

    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text):
            second = "X"
            i += 1
        elif text[i] == text[i + 1]:
            second = "X"
            i += 1
        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col


def process_pair(matrix, pair, encrypt=True):
    a, b = pair
    r1, c1 = find_position(matrix, a)
    r2, c2 = find_position(matrix, b)

    direction = 1 if encrypt else -1

    if r1 == r2:
        return (
            matrix[r1][(c1 + direction) % 5] +
            matrix[r2][(c2 + direction) % 5]
        )

    elif c1 == c2:
        return (
            matrix[(r1 + direction) % 5][c1] +
            matrix[(r2 + direction) % 5][c2]
        )

    else:
        return matrix[r1][c2] + matrix[r2][c1]


def encrypt(text, key):
    matrix = create_matrix(key)
    pairs = prepare_text(text)

    return ''.join(
        process_pair(matrix, pair, True)
        for pair in pairs
    )


def decrypt(text, key):
    matrix = create_matrix(key)
    pairs = prepare_text(text)

    return ''.join(
        process_pair(matrix, pair, False)
        for pair in pairs
    )


if __name__ == "__main__":
    message = "HELLO WORLD"
    key = "SECURITY"

    encrypted = encrypt(message, key)
    decrypted = decrypt(encrypted, key)

    print("Original:", message)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
