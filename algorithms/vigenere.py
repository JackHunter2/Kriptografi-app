def generate_key(text, key):
    key_letters = [char.upper() for char in key if char.isalpha()]

    if not key_letters:
        raise ValueError('Kunci Vigenere harus berisi huruf.')

    expanded = []
    key_index = 0

    for char in text:
        if char.isalpha():
            expanded.append(key_letters[key_index % len(key_letters)])
            key_index += 1
        else:
            expanded.append(char)

    return ''.join(expanded)


def _shift_character(char, shift, encrypt=True):
    base = ord('A') if char.isupper() else ord('a')
    original = ord(char) - base
    total = (original + shift) % 26 if encrypt else (original - shift + 26) % 26
    return chr(total + base), original, total


def vigenere_encrypt(text, key):
    result = ""
    steps = []

    expanded_key = generate_key(text, key)

    for index, char in enumerate(text):
        if char.isalpha():
            key_value = ord(expanded_key[index].upper()) - 65
            encrypted, original, total = _shift_character(char, key_value, encrypt=True)
            result += encrypted
            steps.append({
                'input': char,
                'key_char': expanded_key[index].upper(),
                'formula': f"({original} + {key_value}) mod 26",
                'result_index': total,
                'output': encrypted,
                'expression': f"{char} dengan kunci {expanded_key[index].upper()} -> ({original} + {key_value}) mod 26 = {total} -> {encrypted}"
            })
        else:
            result += char
            steps.append({
                'input': char,
                'key_char': '-',
                'formula': '-',
                'result_index': '-',
                'output': char,
                'expression': f"Karakter non-alfabet '{char}' — disalin tanpa perubahan"
            })

    return result, steps


def vigenere_decrypt(text, key):
    result = ""
    steps = []

    expanded_key = generate_key(text, key)

    for index, char in enumerate(text):
        if char.isalpha():
            key_value = ord(expanded_key[index].upper()) - 65
            decrypted, original, total = _shift_character(char, key_value, encrypt=False)
            result += decrypted
            steps.append({
                'input': char,
                'key_char': expanded_key[index].upper(),
                'formula': f"({original} - {key_value}) mod 26",
                'result_index': total,
                'output': decrypted,
                'expression': f"{char} dengan kunci {expanded_key[index].upper()} -> ({original} - {key_value}) mod 26 = {total} -> {decrypted}"
            })
        else:
            result += char
            steps.append({
                'input': char,
                'key_char': '-',
                'formula': '-',
                'result_index': '-',
                'output': char,
                'expression': f"Karakter non-alfabet '{char}' — disalin tanpa perubahan"
            })

    return result, steps