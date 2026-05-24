import math
import re

import numpy as np


def mod_inverse(a, modulus):
    a = a % modulus
    for candidate in range(1, modulus):
        if (a * candidate) % modulus == 1:
            return candidate
    return None


def determinant(matrix):
    size = matrix.shape[0]

    if size == 1:
        return int(matrix[0, 0])

    if size == 2:
        return int(matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0])

    total = 0
    for col in range(size):
        submatrix = np.delete(np.delete(matrix, 0, axis=0), col, axis=1)
        total += ((-1) ** col) * int(matrix[0, col]) * determinant(submatrix)

    return int(total)


def cofactor_matrix(matrix):
    size = matrix.shape[0]
    cofactors = np.zeros((size, size), dtype=int)

    for row in range(size):
        for col in range(size):
            submatrix = np.delete(np.delete(matrix, row, axis=0), col, axis=1)
            cofactors[row, col] = ((-1) ** (row + col)) * determinant(submatrix)

    return cofactors


def parse_key(key):
    parts = [part for part in re.split(r'[\s,]+', key.strip()) if part]

    if not parts:
        raise ValueError('Kunci Hill tidak boleh kosong.')

    size = int(math.isqrt(len(parts)))
    if size * size != len(parts):
        raise ValueError('Kunci Hill harus membentuk matriks persegi, misalnya 4,9,15,16 untuk 2x2 atau 9 angka untuk 3x3.')

    matrix = np.array([int(part) for part in parts], dtype=int).reshape(size, size)
    det = determinant(matrix) % 26

    if mod_inverse(det, 26) is None:
        raise ValueError('Matriks kunci Hill tidak memiliki invers modulo 26.')

    return matrix


def invert_matrix(matrix):
    det = determinant(matrix) % 26
    det_inv = mod_inverse(det, 26)

    if det_inv is None:
        raise ValueError('Matriks kunci Hill tidak memiliki invers modulo 26.')

    adjugate = cofactor_matrix(matrix).T
    return (det_inv * adjugate) % 26


def process_text(text, block_size):
    letters = ''.join(char.upper() for char in text if char.isalpha()).replace('J', 'I')

    if not letters:
        raise ValueError('Teks Hill Cipher harus berisi huruf.')

    while len(letters) % block_size != 0:
        letters += 'X'

    return letters


def format_expression(matrix, vector, raw_rows, mod_rows, result_text, label):
    rows = []
    rows_tex = []

    for row_index in range(matrix.shape[0]):
        terms = [f"({int(matrix[row_index, col])} x {int(vector[col, 0])})" for col in range(matrix.shape[1])]
        rows.append(f"{' + '.join(terms)} = {raw_rows[row_index]} mod 26 = {mod_rows[row_index]}")
        # make a TeX-friendly version of the same equation
        terms_tex = [f"({int(matrix[row_index, col])}\\times {int(vector[col, 0])})" for col in range(matrix.shape[1])]
        equation_tex = r"" + ' + '.join(terms_tex) + rf" = {raw_rows[row_index]} \bmod 26 = {mod_rows[row_index]}"
        rows_tex.append(equation_tex)

    vector_text = ' '.join(str(int(value)) for value in vector.flatten())
    mod_text = ' '.join(str(int(value)) for value in mod_rows)

    return {
        'pair': label,
        'matrix': matrix.tolist(),
        'vector': vector.flatten().tolist(),
        'raw_rows': raw_rows,
        'mod_rows': mod_rows,
        'output': result_text,
        'row_equations': rows,
        'row_equations_tex': rows_tex,
        'expression': f"P = [{vector_text}]^T, K x P mod 26 = [{mod_text}]^T -> {result_text}",
        'tex': _make_tex_expression(vector.flatten().tolist(), mod_rows, result_text)
    }


def _make_tex_expression(vector_list, mod_rows, result_text):
    def bmatrix_from_list(lst):
        inner = r'\\'.join(str(int(x)) for x in lst)
        return r"\begin{bmatrix}" + inner + r"\end{bmatrix}"

    vec_tex = bmatrix_from_list(vector_list)
    mod_tex = bmatrix_from_list(mod_rows)
    # result_text are letters, show as \text{...}
    res_tex = r"\text{" + result_text + r"}"
    return f"P = {vec_tex}^T,\\; K \\times P \\bmod 26 = {mod_tex}^T \\to {res_tex}"


def multiply_block(matrix, block_text):
    vector = np.array([[ord(char) - 65] for char in block_text], dtype=int)
    raw_rows = []
    mod_rows = []

    for row in range(matrix.shape[0]):
        raw_value = 0
        for col in range(matrix.shape[1]):
            raw_value += int(matrix[row, col]) * int(vector[col, 0])
        raw_rows.append(raw_value)
        mod_rows.append(raw_value % 26)

    output = ''.join(chr(value + 65) for value in mod_rows)
    return format_expression(matrix, vector, raw_rows, mod_rows, output, block_text)


def hill_encrypt(text, key):
    key_matrix = parse_key(key)
    block_size = key_matrix.shape[0]
    prepared_text = process_text(text, block_size)

    result = ""
    steps = []

    for index in range(0, len(prepared_text), block_size):
        block_text = prepared_text[index:index + block_size]
        block = multiply_block(key_matrix, block_text)
        result += block['output']
        steps.append(block)

    return result, {
        'matrix': key_matrix.tolist(),
        'matrix_rows': [{'values': row} for row in key_matrix.tolist()],
        'prepared_text': prepared_text,
        'blocks': steps,
        'formula': 'C = K x P mod 26',
        'block_size': block_size,
        'matrix_size': f'{block_size}x{block_size}'
    }


def hill_decrypt(text, key):
    key_matrix = parse_key(key)
    inverse_matrix = invert_matrix(key_matrix)
    block_size = key_matrix.shape[0]
    prepared_text = ''.join(char.upper() for char in text if char.isalpha())

    while len(prepared_text) % block_size != 0:
        prepared_text += 'X'

    result = ""
    steps = []

    for index in range(0, len(prepared_text), block_size):
        block_text = prepared_text[index:index + block_size]
        block = multiply_block(inverse_matrix, block_text)
        result += block['output']
        block['expression'] = f"C = [{ ' '.join(block_text) }]^T, P = K^-1 x C mod 26 = [{' '.join(str(value) for value in block['mod_rows'])}]^T -> {block['output']}"
        steps.append(block)

    return result, {
        'matrix': inverse_matrix.tolist(),
        'matrix_rows': [{'values': row} for row in inverse_matrix.tolist()],
        'prepared_text': prepared_text,
        'blocks': steps,
        'formula': 'P = K^-1 x C mod 26',
        'original_matrix': key_matrix.tolist(),
        'block_size': block_size,
        'matrix_size': f'{block_size}x{block_size}'
    }