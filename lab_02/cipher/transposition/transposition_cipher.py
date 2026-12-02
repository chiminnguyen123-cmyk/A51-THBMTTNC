class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        if key <= 0:
            raise ValueError("Key must be positive")
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        if key <= 0:
            raise ValueError("Key must be positive")
        rows, extra = divmod(len(text), key)
        columns = []
        start = 0
        for col in range(key):
            length = rows + (col < extra)
            columns.append(text[start:start + length])
            start += length
        return ''.join(column[row] for row in range(rows + 1)
                       for column in columns if row < len(column))
