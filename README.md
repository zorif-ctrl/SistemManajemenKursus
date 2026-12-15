# SISTEM MANAJEMEN KURSUS

## 1. Deskripsi Proyek

Sistem Manajemen Kursus merupakan aplikasi berbasis terminal yang dibuat menggunakan bahasa pemrograman Python. Aplikasi ini digunakan untuk mengelola kegiatan kursus, mulai dari pengelolaan kelas, pendaftaran peserta, pembayaran, hingga pencatatan absensi.

Sistem ini menerapkan konsep Object-Oriented Programming (OOP) dan menggunakan file CSV sebagai media penyimpanan data.

## 2. Fitur Aplikasi

Berikut fitur-fitur yang tersedia:

### Admin
- Login sebagai admin.
- Menambahkan akun instruktur.
- Menambahkan kelas kursus.
- Melihat daftar kelas.
- Melihat data pendaftaran peserta.
- Melihat data pembayaran.

### Peserta
- Membuat akun secara mandiri.
- Login sebagai peserta.
- Melihat daftar kelas yang tersedia.
- Melakukan pendaftaran kelas.
- Melihat status pendaftaran.
- Melakukan pembayaran kelas.
- Melihat status pembayaran.

### Instruktur
- Login sebagai instruktur.
- Melihat kelas yang diajar.
- Mencatat absensi peserta.
- Menentukan keterangan kehadiran peserta.

## 3. Teknologi yang Digunakan

- Bahasa pemrograman: Python
- Penyimpanan data: CSV
- Konsep pemrograman: Object-Oriented Programming (OOP)
- Antarmuka: Command Line Interface (CLI)

## 4. Struktur Folder

```text
SISTEM_MANAJEMEN_KURSUS/
│
├── main.py
├── README.md
│
├── models/
│   ├── __init__.py
│   ├── pengguna.py
│   ├── kelas.py
│   ├── pendaftaran.py
│   ├── pembayaran.py
│   └── absensi.py
│
├── services/
│   ├── __init__.py
│   ├── autentikasi.py
│   └── manajemen_kursus.py
│
├── storage/
│   ├── __init__.py
│   └── penyimpanan_csv.py
│
└── data/
    ├── pengguna.csv
    ├── peserta.csv
    ├── kelas.csv
    ├── pendaftaran.csv
    ├── pembayaran.csv
    └── absensi.csv
```

## 5. Penjelasan Folder

- **main.py**: File utama untuk menjalankan aplikasi dan menampilkan menu.
- **models**: Berisi class yang merepresentasikan objek dalam sistem.
- **services**: Berisi proses autentikasi dan pengelolaan kegiatan kursus.
- **storage**: Berisi class untuk mengelola penyimpanan data CSV.
- **data**: Tempat penyimpanan seluruh data aplikasi dalam format CSV.

File CSV akan dibuat secara otomatis ketika aplikasi dijalankan apabila belum tersedia.

## 6. Cara Menjalankan Aplikasi

### Persyaratan
- Python sudah terpasang di komputer.
- Editor kode seperti Visual Studio Code.
- Terminal atau Command Prompt.

### Langkah Menjalankan

1. Buka folder proyek `SISTEM_MANAJEMEN_KURSUS`.
2. Buka terminal pada folder tersebut.
3. Jalankan perintah berikut:

```bash
python main.py
```

4. Jika belum terdapat akun admin, sistem akan meminta pengguna membuat akun admin pertama.
5. Setelah akun admin dibuat, pengguna dapat melakukan login.
6. Peserta dapat membuat akun melalui menu registrasi peserta.

## 7. Alur Penggunaan Sistem

1. Admin membuat akun instruktur.
2. Admin menambahkan kelas kursus.
3. Peserta membuat akun dan melakukan login.
4. Peserta melihat kelas yang tersedia dan melakukan pendaftaran.
5. Peserta melakukan pembayaran kelas.
6. Sistem memperbarui status pembayaran menjadi Lunas dan status pendaftaran menjadi Diterima.
7. Instruktur melihat kelas yang diajar dan mencatat absensi peserta.

## 8. Penyimpanan Data

Aplikasi menggunakan file CSV untuk menyimpan data secara permanen.

| File CSV | Fungsi |
|---|---|
| pengguna.csv | Menyimpan data akun pengguna dan role |
| peserta.csv | Menyimpan detail peserta |
| kelas.csv | Menyimpan data kelas kursus |
| pendaftaran.csv | Menyimpan data pendaftaran |
| pembayaran.csv | Menyimpan data pembayaran |
| absensi.csv | Menyimpan data kehadiran peserta |

## 9. Konsep OOP yang Diterapkan

Aplikasi ini menerapkan empat konsep utama Object-Oriented Programming:

- **Encapsulation**: Melindungi atribut menggunakan atribut private dan property.
- **Inheritance**: Menggunakan class turunan Admin, Peserta, dan Instruktur dari class Pengguna.
- **Polymorphism**: Menggunakan implementasi method `hak_akses()` yang berbeda pada setiap class turunan.
- **Abstraction**: Menggunakan Abstract Base Class (ABC) dan abstract method pada class Pengguna.

## 10. Catatan

- Pembayaran dalam aplikasi merupakan simulasi dan tidak terhubung dengan layanan perbankan atau payment gateway.
- Data aplikasi disimpan dalam file CSV pada folder `data`.
- Jangan menghapus file CSV jika masih ingin menggunakan data yang sudah tersimpan.

---

**Proyek Sistem Manajemen Kursus**

Dibuat sebagai tugas akhir mata kuliah Pemrograman Berorientasi Objek (PBO).