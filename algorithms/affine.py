def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x

    return None



def affine_encrypt(text, a, b):
    if mod_inverse(a % 26, 26) is None:
        raise ValueError('Nilai a harus koprima dengan 26.')

    result = ""
    steps = []

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            x = ord(char) - base
            total = (a * x + b) % 26
            encrypted = chr(total + base)

            result += encrypted

            steps.append(
                {
                    'input': char,
                    'formula': f"({a}*{x}+{b}) mod 26",
                    'result_index': total,
                    'output': encrypted,
                    'expression': f"{char} -> ({a}*{x}+{b}) mod 26 = {total} -> {encrypted}"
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



def affine_decrypt(text, a, b):
    a_inv = mod_inverse(a % 26, 26)

    if a_inv is None:
        raise ValueError('Nilai a harus koprima dengan 26.')

    result = ""
    steps = []

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            y = ord(char) - base
            total = (a_inv * (y - b)) % 26
            decrypted = chr(total + base)

            result += decrypted

            steps.append(
                {
                    'input': char,
                    'formula': f"{a_inv}*({y}-{b}) mod 26",
                    'result_index': total,
                    'output': decrypted,
                    'expression': f"{char} -> {a_inv}*({y}-{b}) mod 26 = {total} -> {decrypted}"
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