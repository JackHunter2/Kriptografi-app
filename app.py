from collections import Counter
from datetime import datetime
import json
import re
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from algorithms.affine import affine_decrypt, affine_encrypt
from algorithms.caesar import caesar_decrypt, caesar_encrypt
from algorithms.hill import hill_decrypt, hill_encrypt
from algorithms.playfair import playfair_decrypt, playfair_encrypt
from algorithms.vigenere import vigenere_decrypt, vigenere_encrypt


app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / 'history.json'

ALGORITHMS = {
    'caesar': {
        'label': 'Caesar Cipher',
        'description': 'Pergeseran alfabet sederhana yang mudah dipahami dan cepat untuk demonstrasi dasar.',
        'strength': 'Sangat cocok untuk belajar konsep shift dan modulo.',
        'sample': 'HELLO WORLD'
    },
    'vigenere': {
        'label': 'Vigenere Cipher',
        'description': 'Kunci berulang membuat pola sandi lebih variatif dibanding Caesar.',
        'strength': 'Bagus untuk menunjukkan penggunaan kata kunci.',
        'sample': 'CRYPTOGRAPHY IS FUN'
    },
    'affine': {
        'label': 'Affine Cipher',
        'description': 'Menggabungkan perkalian dan penjumlahan modulo untuk transformasi alfabet.',
        'strength': 'Menunjukkan operasi matematika yang lebih kaya daripada shift biasa.',
        'sample': 'MATEMATIKA DISKRIT'
    },
    'hill': {
        'label': 'Hill Cipher',
        'description': 'Memproses blok huruf dengan matriks n x n agar pola lebih kompleks.',
        'strength': 'Bagus untuk visualisasi aljabar linear pada kriptografi klasik.',
        'sample': 'PAYMOREMONEY'
    },
    'playfair': {
        'label': 'Playfair Cipher',
        'description': 'Cipher digraf yang menukar pasangan huruf berdasarkan matriks 5x5.',
        'strength': 'Lebih menarik karena bekerja per pasangan huruf.',
        'sample': 'HIDDEN MESSAGE'
    }
}

OPERATION_LABELS = {
    'encrypt': 'Enkripsi',
    'decrypt': 'Dekripsi'
}


def load_history():
    if not HISTORY_FILE.exists():
        return []

    raw = HISTORY_FILE.read_text(encoding='utf-8').strip()
    if not raw:
        return []

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []

    if isinstance(data, list):
        return data

    if isinstance(data, dict) and isinstance(data.get('history'), list):
        return data['history']

    return []


def save_history(entry):
    history = load_history()
    history.insert(0, entry)
    HISTORY_FILE.write_text(json.dumps(history, indent=2, ensure_ascii=False), encoding='utf-8')


def clear_history():
    HISTORY_FILE.write_text('[]', encoding='utf-8')


def build_context(selected_algorithm='caesar', selected_operation='encrypt', form_data=None, error=None):
    history = load_history()
    return {
        'algorithms': ALGORITHMS,
        'history_count': len(history),
        'recent_history': history[:3],
        'selected_algorithm': selected_algorithm,
        'selected_operation': selected_operation,
        'form_data': form_data or {},
        'error': error,
        'sample_texts': {
            key: value['sample'] for key, value in ALGORITHMS.items()
        }
    }


@app.route('/')
def index():
    return render_template('index.html', **build_context())


@app.route('/process', methods=['POST'])
def process():
    algorithm = request.form.get('algorithm', 'caesar')
    operation = request.form.get('operation', 'encrypt')
    text = request.form.get('text', '')

    try:
        if algorithm == 'caesar':
            key = int(request.form.get('caesar_key', '3'))
            if not (1 <= abs(key) <= 25):
                raise ValueError('Kunci Caesar harus dalam rentang 1 sampai 25.')
            result, steps = caesar_encrypt(text, key) if operation == 'encrypt' else caesar_decrypt(text, key)
        elif algorithm == 'vigenere':
            key = request.form.get('vigenere_key', '')
            result, steps = vigenere_encrypt(text, key) if operation == 'encrypt' else vigenere_decrypt(text, key)
        elif algorithm == 'affine':
            a = int(request.form.get('affine_a', '5'))
            b = int(request.form.get('affine_b', '8'))
            result, steps = affine_encrypt(text, a, b) if operation == 'encrypt' else affine_decrypt(text, a, b)
        elif algorithm == 'hill':
            key = request.form.get('hill_key', '')
            result, steps = hill_encrypt(text, key) if operation == 'encrypt' else hill_decrypt(text, key)
        elif algorithm == 'playfair':
            key = request.form.get('playfair_key', '')
            result, steps = playfair_encrypt(text, key) if operation == 'encrypt' else playfair_decrypt(text, key)
        else:
            raise ValueError('Algoritma tidak dikenal.')

        history_entry = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'algorithm': algorithm,
            'operation': operation,
            'text': text,
            'result': result
        }
        save_history(history_entry)

        # Determine formula string for display with sensible fallbacks
        FORMULA_MAP = {
            'caesar': {
                'encrypt': 'C = (P + k) mod 26',
                'decrypt': 'P = (C - k) mod 26'
            },
            'vigenere': {
                'encrypt': 'C_i = (P_i + K_i) mod 26',
                'decrypt': 'P_i = (C_i - K_i) mod 26'
            },
            'affine': {
                'encrypt': 'C = (a \cdot P + b) mod 26',
                'decrypt': 'P = a^{-1} \cdot (C - b) mod 26'
            },
            'hill': {
                'encrypt': 'C = K \times P \; (mod\;26)',
                'decrypt': 'P = K^{-1} \times C \; (mod\;26)'
            },
            'playfair': {
                'encrypt': 'Aturan Playfair: baris/kolom/persegi panjang',
                'decrypt': 'Aturan Playfair (kebalikan enkripsi)'
            }
        }

        if isinstance(steps, dict):
            formula_str = steps.get('formula') or FORMULA_MAP.get(algorithm, {}).get(operation)
        else:
            formula_str = FORMULA_MAP.get(algorithm, {}).get(operation)

        return render_template(
            'result.html',
            algorithm=algorithm,
            algorithm_info=ALGORITHMS[algorithm],
            operation=operation,
            operation_label=OPERATION_LABELS[operation],
            input_text=text,
            result=result,
            steps=steps,
            formula=formula_str,
            detail_blocks=steps.get('blocks') if isinstance(steps, dict) else steps,
            matrix=steps.get('matrix') if isinstance(steps, dict) else None,
            matrix_rows=steps.get('matrix_rows') if isinstance(steps, dict) else None,
            pairs=steps.get('pairs') if isinstance(steps, dict) else None,
            prepared_text=steps.get('prepared_text') if isinstance(steps, dict) else None,
            block_size=steps.get('block_size') if isinstance(steps, dict) else None,
            matrix_size=steps.get('matrix_size') if isinstance(steps, dict) else None,
            history_count=len(load_history())
        )
    except Exception as exc:
        return render_template(
            'index.html',
            **build_context(
                selected_algorithm=algorithm,
                selected_operation=operation,
                form_data=request.form,
                error=str(exc)
            )
        ), 400


@app.route('/history')
def history():
    history_data = load_history()
    summary = {
        'total': len(history_data),
        'encrypt': sum(1 for item in history_data if item.get('operation') == 'encrypt'),
        'decrypt': sum(1 for item in history_data if item.get('operation') == 'decrypt'),
        'latest': history_data[0]['timestamp'] if history_data else None,
    }
    algorithm_counts = Counter(item.get('algorithm', 'unknown') for item in history_data)

    return render_template(
        'history.html',
        history=history_data,
        summary=summary,
        algorithm_counts=algorithm_counts,
        algorithms=ALGORITHMS
    )


@app.route('/history/clear', methods=['POST'])
def history_clear():
    clear_history()
    return redirect(url_for('history'))


if __name__ == '__main__':
    app.run(debug=True)