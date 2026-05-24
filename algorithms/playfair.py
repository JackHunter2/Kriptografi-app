ALPHABET = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'


def build_matrix(key):
    cleaned_key = ''.join(char.upper() for char in key if char.isalpha()).replace('J', 'I')
    sequence = []
    seen = set()

    for char in cleaned_key + ALPHABET:
        if char not in seen and char in ALPHABET:
            seen.add(char)
            sequence.append(char)

    return [sequence[index:index + 5] for index in range(0, 25, 5)]


def matrix_to_rows(matrix):
    return [{'row_index': index + 1, 'values': row} for index, row in enumerate(matrix)]


def find_position(matrix, char):
    for row_index, row in enumerate(matrix):
        if char in row:
            return row_index, row.index(char)

    raise ValueError(f'Huruf {char} tidak ditemukan di matriks Playfair.')


def prepare_text(text):
    letters = ''.join(char.upper() for char in text if char.isalpha()).replace('J', 'I')

    if not letters:
        raise ValueError('Teks Playfair harus berisi huruf.')

    pairs = []
    index = 0

    while index < len(letters):
        first = letters[index]
        if index + 1 < len(letters):
            second = letters[index + 1]
            if first == second:
                pairs.append(first + 'X')
                index += 1
            else:
                pairs.append(first + second)
                index += 2
        else:
            pairs.append(first + 'X')
            index += 1

    return pairs


def transform_pair(matrix, pair, decrypt=False):
    r1, c1 = find_position(matrix, pair[0])
    r2, c2 = find_position(matrix, pair[1])

    if r1 == r2:
        shift = -1 if decrypt else 1
        return matrix[r1][(c1 + shift) % 5] + matrix[r2][(c2 + shift) % 5]

    if c1 == c2:
        shift = -1 if decrypt else 1
        return matrix[(r1 + shift) % 5][c1] + matrix[(r2 + shift) % 5][c2]

    return matrix[r1][c2] + matrix[r2][c1]


def playfair_encrypt(text, key):
    matrix = build_matrix(key)
    pairs = prepare_text(text)

    result = ""
    steps = []

    for pair in pairs:
        transformed = transform_pair(matrix, pair, decrypt=False)
        result += transformed
        r1, c1 = find_position(matrix, pair[0])
        r2, c2 = find_position(matrix, pair[1])
        rule = 'satu baris' if r1 == r2 else 'satu kolom' if c1 == c2 else 'persegi panjang'
        steps.append({
            'pair': pair,
            'rule': rule,
            'positions': [(r1 + 1, c1 + 1), (r2 + 1, c2 + 1)],
            'output': transformed,
            'expression': f'{pair} -> {transformed} ({rule})'
        })

    return result, {
        'matrix': matrix,
        'matrix_rows': matrix_to_rows(matrix),
        'pairs': pairs,
        'blocks': steps,
        'formula': 'Aturan Playfair: baris geser kanan, kolom geser bawah, selain itu tukar sudut persegi panjang'
    }


def playfair_decrypt(text, key):
    matrix = build_matrix(key)
    letters = ''.join(char.upper() for char in text if char.isalpha())

    if len(letters) % 2 != 0:
        letters += 'X'

    pairs = [letters[index:index + 2] for index in range(0, len(letters), 2)]

    result = ""
    steps = []

    for pair in pairs:
        transformed = transform_pair(matrix, pair, decrypt=True)
        result += transformed
        r1, c1 = find_position(matrix, pair[0])
        r2, c2 = find_position(matrix, pair[1])
        rule = 'satu baris' if r1 == r2 else 'satu kolom' if c1 == c2 else 'persegi panjang'
        steps.append({
            'pair': pair,
            'rule': rule,
            'positions': [(r1 + 1, c1 + 1), (r2 + 1, c2 + 1)],
            'output': transformed,
            'expression': f'{pair} -> {transformed} ({rule})'
        })

    return result, {
        'matrix': matrix,
        'matrix_rows': matrix_to_rows(matrix),
        'pairs': pairs,
        'blocks': steps,
        'formula': 'Aturan Playfair kebalikan dari enkripsi: baris geser kiri, kolom geser atas, selain itu tukar sudut persegi panjang'
    }