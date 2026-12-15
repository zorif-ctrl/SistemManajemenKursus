
from datetime import date

from models.kelas import Kelas
from models.pendaftaran import Pendaftaran
from models.pembayaran import Pembayaran
from models.absensi import Absensi


class ManajemenKursus:

    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan

    def tambah_kelas(self, admin, nama_kelas, id_instruktur, jadwal, biaya):
        if admin.role != "admin":
            raise PermissionError("Hanya admin yang boleh menambah kelas")

        if not nama_kelas or not jadwal:
            raise ValueError("Nama kelas dan jadwal wajib diisi")

        biaya = float(biaya)

        if biaya <= 0:
            raise ValueError("Biaya kelas harus lebih dari 0")

        pengguna = self.penyimpanan.baca_data("pengguna.csv")

        instruktur_ada = any(
            data["id_pengguna"] == id_instruktur
            and data["role"] == "instruktur"
            for data in pengguna
        )

        if not instruktur_ada:
            raise ValueError("Instruktur tidak ditemukan")

        data_kelas = self.penyimpanan.baca_data("kelas.csv")
        id_kelas = f"K{len(data_kelas) + 1:03d}"

        kelas = Kelas(
            id_kelas, nama_kelas, id_instruktur, jadwal, biaya
        )

        data_baru = {
            "id_kelas": kelas.id_kelas,
            "nama_kelas": kelas.nama_kelas,
            "id_instruktur": kelas.id_instruktur,
            "jadwal": kelas.jadwal,
            "biaya": kelas.biaya
        }

        self.penyimpanan.tambah_data("kelas.csv", data_baru)

        return kelas

    def lihat_kelas(self):
        data = self.penyimpanan.baca_data("kelas.csv")

        daftar_kelas = []

        for baris in data:
            kelas = Kelas(
                baris["id_kelas"],
                baris["nama_kelas"],
                baris["id_instruktur"],
                baris["jadwal"],
                float(baris["biaya"])
            )

            daftar_kelas.append(kelas)

        return daftar_kelas

    def daftar_kelas(self, peserta, id_kelas):
        if peserta.role != "peserta":
            raise PermissionError("Hanya peserta yang boleh mendaftar")

        data_peserta = self.penyimpanan.baca_data("peserta.csv")

        id_peserta = None

        for data in data_peserta:
            if data["id_pengguna"] == peserta.id_pengguna:
                id_peserta = data["id_peserta"]
                break

        if id_peserta is None:
            raise ValueError("Data peserta tidak ditemukan")

        kelas_ada = any(
            kelas.id_kelas == id_kelas
            for kelas in self.lihat_kelas()
        )

        if not kelas_ada:
            raise ValueError("Kelas tidak ditemukan")

        data_pendaftaran = self.penyimpanan.baca_data("pendaftaran.csv")

        for data in data_pendaftaran:
            if (
                data["id_peserta"] == id_peserta
                and data["id_kelas"] == id_kelas
            ):
                raise ValueError("Peserta sudah mendaftar kelas ini")

        id_pendaftaran = f"D{len(data_pendaftaran) + 1:03d}"

        pendaftaran = Pendaftaran(
            id_pendaftaran,
            id_peserta,
            id_kelas,
            date.today().isoformat()
        )

        data_baru = {
            "id_pendaftaran": pendaftaran.id_pendaftaran,
            "id_peserta": pendaftaran.id_peserta,
            "id_kelas": pendaftaran.id_kelas,
            "tanggal_daftar": pendaftaran.tanggal_daftar,
            "status": pendaftaran.status
        }

        self.penyimpanan.tambah_data("pendaftaran.csv", data_baru)

        return pendaftaran

    def bayar_peserta(self, peserta, id_pendaftaran, jumlah):
        if peserta.role != "peserta":
            raise PermissionError("Hanya peserta yang boleh membayar")

        data_peserta = self.penyimpanan.baca_data("peserta.csv")

        id_peserta = None

        for data in data_peserta:
            if data["id_pengguna"] == peserta.id_pengguna:
                id_peserta = data["id_peserta"]
                break

        if id_peserta is None:
            raise ValueError("Data peserta tidak ditemukan")

        data_pendaftaran = self.penyimpanan.baca_data("pendaftaran.csv")

        pendaftaran = None

        for data in data_pendaftaran:
            if data["id_pendaftaran"] == id_pendaftaran:
                pendaftaran = data
                break

        if pendaftaran is None:
            raise ValueError("Pendaftaran tidak ditemukan")

        if pendaftaran["id_peserta"] != id_peserta:
            raise PermissionError("Pendaftaran bukan milik kamu")

        if pendaftaran["status"] != "Menunggu":
            raise ValueError("Pendaftaran ini tidak bisa dibayar")

        data_kelas = self.penyimpanan.baca_data("kelas.csv")

        kelas = None

        for data in data_kelas:
            if data["id_kelas"] == pendaftaran["id_kelas"]:
                kelas = data
                break

        if kelas is None:
            raise ValueError("Data kelas tidak ditemukan")

        jumlah = float(jumlah)

        if jumlah <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari 0")

        if jumlah != float(kelas["biaya"]):
            raise ValueError("Jumlah pembayaran tidak sesuai biaya kelas")

        data_pembayaran = self.penyimpanan.baca_data("pembayaran.csv")

        for data in data_pembayaran:
            if data["id_pendaftaran"] == id_pendaftaran:
                raise ValueError("Pembayaran sudah tercatat")

        id_pembayaran = f"BY{len(data_pembayaran) + 1:03d}"

        pembayaran = Pembayaran(
            id_pembayaran,
            id_pendaftaran,
            jumlah,
            date.today().isoformat(),
            "Lunas"
        )

        data_baru = {
            "id_pembayaran": pembayaran.id_pembayaran,
            "id_pendaftaran": pembayaran.id_pendaftaran,
            "jumlah": pembayaran.jumlah,
            "tanggal_bayar": pembayaran.tanggal_bayar,
            "status": pembayaran.status
        }

        self.penyimpanan.tambah_data("pembayaran.csv", data_baru)

        berhasil = self.penyimpanan.ubah_data(
            "pendaftaran.csv",
            "id_pendaftaran",
            id_pendaftaran,
            {"status": "Diterima"}
        )

        if not berhasil:
            raise ValueError("Gagal memperbarui status pendaftaran")

        return pembayaran

    def catat_absensi(self, instruktur, id_pendaftaran, keterangan):
        if instruktur.role != "instruktur":
            raise PermissionError("Hanya instruktur yang boleh mencatat absensi")

        keterangan_valid = ["Hadir", "Izin", "Sakit", "Alfa"]

        if keterangan not in keterangan_valid:
            raise ValueError("Keterangan absensi tidak valid")

        data_pendaftaran = self.penyimpanan.baca_data("pendaftaran.csv")

        pendaftaran = None

        for data in data_pendaftaran:
            if data["id_pendaftaran"] == id_pendaftaran:
                pendaftaran = data
                break

        if pendaftaran is None:
            raise ValueError("Pendaftaran tidak ditemukan")

        if pendaftaran["status"] != "Diterima":
            raise ValueError("Peserta belum diterima atau belum membayar")

        data_kelas = self.penyimpanan.baca_data("kelas.csv")

        kelas_ditemukan = False

        for data in data_kelas:
            if (
                data["id_kelas"] == pendaftaran["id_kelas"]
                and data["id_instruktur"] == instruktur.id_pengguna
            ):
                kelas_ditemukan = True
                break

        if not kelas_ditemukan:
            raise PermissionError("Instruktur tidak mengajar kelas ini")

        data_absensi = self.penyimpanan.baca_data("absensi.csv")

        for data in data_absensi:
            if (
                data["id_pendaftaran"] == id_pendaftaran
                and data["tanggal"] == date.today().isoformat()
            ):
                raise ValueError("Absensi hari ini sudah dicatat")

        id_absensi = f"AB{len(data_absensi) + 1:03d}"

        absensi = Absensi(
            id_absensi,
            id_pendaftaran,
            date.today().isoformat(),
            keterangan
        )

        data_baru = {
            "id_absensi": absensi.id_absensi,
            "id_pendaftaran": absensi.id_pendaftaran,
            "tanggal": absensi.tanggal,
            "keterangan": absensi.keterangan
        }

        self.penyimpanan.tambah_data("absensi.csv", data_baru)

        return absensi
