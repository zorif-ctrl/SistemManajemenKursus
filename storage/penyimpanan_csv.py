import csv
import os

class PenyimpananCSV:

    def __init__(self, folder="data"):
        self.folder = folder

        os.makedirs(self.folder, exist_ok=True)

        self.struktur_csv = {
            "pengguna.csv": [
                "id_pengguna", "nama", "username", "password", "role"
            ],
            "peserta.csv": [
                "id_peserta", "id_pengguna", "no_hp", "alamat"
            ],
            "kelas.csv": [
                "id_kelas", "nama_kelas", "id_instruktur", "jadwal", "biaya"
            ],
            "pendaftaran.csv": [
                "id_pendaftaran", "id_peserta", "id_kelas",
                "tanggal_daftar", "status"
            ],
            "pembayaran.csv": [
                "id_pembayaran", "id_pendaftaran",
                "jumlah", "tanggal_bayar", "status"
            ],
            "absensi.csv": [
                "id_absensi", "id_pendaftaran", "tanggal", "keterangan"
            ]
        }

        self.buat_file_csv()

    def buat_file_csv(self):
        for nama_file, kolom in self.struktur_csv.items():
            path = os.path.join(self.folder, nama_file)

            if not os.path.exists(path):
                with open(path, "w", newline="", encoding="utf-8") as file:
                    writer = csv.DictWriter(file, fieldnames=kolom)
                    writer.writeheader()

    def baca_data(self, nama_file):
        if nama_file not in self.struktur_csv:
            raise ValueError("Nama file CSV tidak terdaftar")

        path = os.path.join(self.folder, nama_file)

        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    def tambah_data(self, nama_file, data):
        if nama_file not in self.struktur_csv:
            raise ValueError("Nama file CSV tidak terdaftar")

        path = os.path.join(self.folder, nama_file)

        with open(path, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=self.struktur_csv[nama_file]
            )
            writer.writerow(data)

    def ubah_data(self, nama_file, kolom_id, nilai_id, data_baru):
        data = self.baca_data(nama_file)
        ditemukan = False

        for baris in data:
            if baris[kolom_id] == str(nilai_id):
                baris.update(data_baru)
                ditemukan = True

        if not ditemukan:
            return False

        path = os.path.join(self.folder, nama_file)

        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=self.struktur_csv[nama_file]
            )
            writer.writeheader()
            writer.writerows(data)

        return True

    def hapus_data(self, nama_file, kolom_id, nilai_id):
        data = self.baca_data(nama_file)

        data_baru = [
            baris for baris in data
            if baris[kolom_id] != str(nilai_id)
        ]

        if len(data) == len(data_baru):
            return False

        path = os.path.join(self.folder, nama_file)

        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=self.struktur_csv[nama_file]
            )
            writer.writeheader()
            writer.writerows(data_baru)

        return True
