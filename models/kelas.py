class Kelas:

    def __init__(self, id_kelas, nama_kelas, id_instruktur, jadwal, biaya):
        self.__id_kelas = id_kelas
        self.__nama_kelas = nama_kelas
        self.__id_instruktur = id_instruktur
        self.__jadwal = jadwal
        self.__biaya = biaya

    @property
    def id_kelas(self):
        return self.__id_kelas

    @property
    def nama_kelas(self):
        return self.__nama_kelas

    @property
    def id_instruktur(self):
        return self.__id_instruktur

    @property
    def jadwal(self):
        return self.__jadwal

    @property
    def biaya(self):
        return self.__biaya

    def ubah_jadwal(self, jadwal_baru):
        self.__jadwal = jadwal_baru

    def ubah_biaya(self, biaya_baru):
        if biaya_baru < 0:
            raise ValueError("Biaya tidak boleh negatif")

        self.__biaya = biaya_baru

    def tampilkan_info(self):
        return (
            f"ID Kelas: {self.id_kelas}\n"
            f"Nama Kelas: {self.nama_kelas}\n"
            f"ID Instruktur: {self.id_instruktur}\n"
            f"Jadwal: {self.jadwal}\n"
            f"Biaya: Rp{self.biaya:,.0f}"
        )
