class Pendaftaran:

    def __init__(self, id_pendaftaran, id_peserta, id_kelas, tanggal_daftar, status="Menunggu"):
        self.__id_pendaftaran = id_pendaftaran
        self.__id_peserta = id_peserta
        self.__id_kelas = id_kelas
        self.__tanggal_daftar = tanggal_daftar
        self.__status = status

    @property
    def id_pendaftaran(self):
        return self.__id_pendaftaran

    @property
    def id_peserta(self):
        return self.__id_peserta

    @property
    def id_kelas(self):
        return self.__id_kelas

    @property
    def tanggal_daftar(self):
        return self.__tanggal_daftar

    @property
    def status(self):
        return self.__status

    def ubah_status(self, status_baru):
        status_valid = ["Menunggu", "Diterima", "Ditolak"]

        if status_baru not in status_valid:
            raise ValueError("Status pendaftaran tidak valid")

        self.__status = status_baru

    def tampilkan_info(self):
        return (
            f"ID Pendaftaran: {self.id_pendaftaran}\n"
            f"ID Peserta: {self.id_peserta}\n"
            f"ID Kelas: {self.id_kelas}\n"
            f"Tanggal Daftar: {self.tanggal_daftar}\n"
            f"Status: {self.status}"
        )
