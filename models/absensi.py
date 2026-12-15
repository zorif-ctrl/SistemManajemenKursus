
class Absensi:

    def __init__(self, id_absensi, id_pendaftaran, tanggal, keterangan="Hadir"):
        self.__id_absensi = id_absensi
        self.__id_pendaftaran = id_pendaftaran
        self.__tanggal = tanggal
        self.__keterangan = keterangan

    @property
    def id_absensi(self):
        return self.__id_absensi

    @property
    def id_pendaftaran(self):
        return self.__id_pendaftaran

    @property
    def tanggal(self):
        return self.__tanggal

    @property
    def keterangan(self):
        return self.__keterangan

    def ubah_keterangan(self, keterangan_baru):
        keterangan_valid = ["Hadir", "Izin", "Sakit", "Alfa"]

        if keterangan_baru not in keterangan_valid:
            raise ValueError("Keterangan absensi tidak valid")

        self.__keterangan = keterangan_baru

    def tampilkan_info(self):
        return (
            f"ID Absensi: {self.id_absensi}\n"
            f"ID Pendaftaran: {self.id_pendaftaran}\n"
            f"Tanggal: {self.tanggal}\n"
            f"Keterangan: {self.keterangan}"
        )
