def caesar_encrypt(text, shift):
    result = ""
    steps = []

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            old = ord(char) - start
            new = (old + shift) % 26
            encrypted = chr(new + start)

            result += encrypted

            steps.append(
                {
                    'input': char,
                    'formula': f"({old} + {shift}) mod 26",
                    'result_index': new,
                    'output': encrypted,
                    'expression': f"{char} -> ({old} + {shift}) mod 26 = {new} -> {encrypted}"
                }
            )
        else:
            result += char
            steps.append({
                'input': char,
                'formula': '-',
                'result_index': '-',
                'output': char,
                'expression': f"Karakter non-alfabet '{char}' — disalin tanpa perubahan"
            })

    return result, steps


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)