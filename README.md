# KriptoStudio

KriptoStudio adalah aplikasi web edukasi kriptografi klasik berbasis Flask untuk mencoba, memahami, dan membandingkan lima algoritma sandi populer: Caesar, Vigenere, Affine, Hill, dan Playfair.

Aplikasi ini menampilkan hasil enkripsi/dekripsi, langkah perhitungan yang detail, visualisasi matriks, tema gelap/terang, salin hasil, unduh output, dan riwayat proses agar cocok dipakai sebagai media belajar maupun demo proyek.

## Kenapa KriptoStudio

- Interaktif dan mudah dipahami untuk pemula
- Menampilkan proses, bukan hanya hasil akhir
- Mendukung visualisasi matematika untuk algoritma yang lebih kompleks
- Responsif untuk desktop dan mobile
- Cocok untuk presentasi, tugas kuliah, dan portofolio GitHub

## Fitur Utama

- Enkripsi dan dekripsi untuk 5 algoritma klasik
- Langkah perhitungan yang ditampilkan secara detail
- Visualisasi matriks untuk Hill dan Playfair
- Tema terang dan gelap
- Salin hasil dan unduh output
- Riwayat proses sederhana
- Antarmuka responsif dan modern

## Teknologi

- Python 3.11+
- Flask 3
- NumPy
- Bootstrap 5
- KaTeX
- Custom CSS dan JavaScript

## Demo Singkat

- Pilih algoritma
- Masukkan teks dan kunci
- Klik proses
- Lihat hasil akhir dan penjelasan langkah demi langkah

## Struktur Proyek

- `app.py` - aplikasi Flask utama
- `algorithms/` - implementasi Caesar, Vigenere, Affine, Hill, dan Playfair
- `templates/` - halaman HTML
- `static/` - CSS dan JavaScript
- `history.json` - data riwayat proses
- `render.yaml` - konfigurasi deploy Render
- `Procfile` - start command untuk platform yang membutuhkannya

## Instalasi Lokal

1. Clone repository.

   ```bash
   git clone https://github.com/<username>/<repository>.git
   cd <repository>
   ```

2. Buat virtual environment dan aktifkan.

   Windows:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   macOS / Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependency.

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Jalankan aplikasi.

   ```bash
   python app.py
   ```

5. Buka browser ke:

   ```text
   http://127.0.0.1:5000
   ```

## Deploy ke Render

Repository ini sudah dilengkapi `render.yaml`, jadi proses deploy ke Render lebih cepat.

### Opsi Blueprint

1. Push repository ke GitHub.
2. Buka Render Dashboard.
3. Pilih **New** > **Blueprint**.
4. Hubungkan repository ini.
5. Render akan membaca `render.yaml` secara otomatis.
6. Setelah deploy selesai, buka URL aplikasi dari Render.

### Opsi Manual

1. Buka **New** > **Web Service**.
2. Hubungkan repository GitHub.
3. Pilih environment **Python**.
4. Build Command:

   ```bash
   pip install -r requirements.txt
   ```

5. Start Command:

   ```bash
   gunicorn app:app
   ```

6. Pastikan service berhasil start, lalu buka URL Render yang diberikan.

## Domain Custom `.my.id`

Contoh: `kripto-namamahasiswa.my.id`

### Subdomain

Jika memakai subdomain seperti `www.kripto-namamahasiswa.my.id`:

1. Tambahkan custom domain di Render.
2. Ikuti target DNS yang diberikan Render.
3. Tambahkan CNAME di panel domain `.my.id` sesuai instruksi Render.

### Domain Utama

Jika memakai domain utama:

1. Tambahkan A record atau ALIAS/ANAME sesuai dukungan registrar.
2. Ikuti IP/target yang diberikan Render.
3. Jika perlu, gunakan `www` sebagai domain utama lalu redirect domain utama ke `www`.

### HTTPS / SSL

- Render menyediakan HTTPS otomatis setelah domain terverifikasi.
- Pastikan DNS sudah benar dan tunggu propagasi beberapa menit sampai beberapa jam.

## Catatan Penting untuk Render

`history.json` disimpan lokal di filesystem aplikasi. Pada Render free/web service, filesystem bersifat sementara, jadi riwayat bisa hilang saat redeploy atau restart.

Pastikan dependency `gunicorn` tetap ada di `requirements.txt` karena Render akan menjalankan service dengan WSGI server tersebut.

Jika ingin riwayat permanen, gunakan salah satu opsi berikut:

- Render Persistent Disk
- Database eksternal seperti PostgreSQL
- Object storage atau file storage eksternal

## Cara Pakai

1. Pilih algoritma.
2. Pilih operasi enkripsi atau dekripsi.
3. Masukkan teks dan kunci.
4. Klik proses.
5. Lihat hasil dan langkah perhitungannya.

## Tips Validasi Kunci

- Caesar: key 1–25
- Vigenere: kunci huruf
- Affine: nilai `a` harus koprima dengan 26
- Hill: jumlah angka harus membentuk matriks persegi dan matriks harus invertibel modulo 26
- Playfair: key akan diproses ke matriks 5x5 dengan huruf J digabung ke I

## Pengembangan

Jika ingin menambah fitur, alur umum yang dipakai:

1. Tambahkan logika di folder `algorithms/`
2. Tambahkan data ke `app.py`
3. Perbarui template di `templates/`
4. Sesuaikan styling/JS di `static/`

## Lisensi

Tambahkan lisensi sesuai kebutuhan proyek Anda, misalnya MIT.
